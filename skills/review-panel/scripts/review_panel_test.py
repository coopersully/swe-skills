#!/usr/bin/env python3

import json
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from types import SimpleNamespace
import contextlib
import io
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

import review_panel

CONFIG = {
    "defaultPreset": "a",
    "reviewSkill": "review-pr",
    "timeoutMinutes": 45,
    "coderabbitStartGraceMinutes": 10,
    "presets": {
        "a": [{"label": "opus", "harness": "claude", "model": "claude-opus-5-5"}],
        "b": [{"label": "sol", "harness": "codex", "model": "gpt-6-sol", "effort": "high"}],
    },
}


class ConfigTest(unittest.TestCase):
    def test_shipped_config_presets_are_valid(self):
        config = review_panel.load_config(user_config_path="/nonexistent")
        for name in config["presets"]:
            self.assertTrue(review_panel.resolve_reviewers(config, preset=name, env={}))
        self.assertIn(config["defaultPreset"], config["presets"])

    def test_user_override_merges_presets_and_default(self):
        with tempfile.TemporaryDirectory() as tmp:
            base, user = Path(tmp) / "config.json", Path(tmp) / "user.json"
            base.write_text(json.dumps(CONFIG))
            user.write_text(json.dumps({"defaultPreset": "c", "presets": {"c": CONFIG["presets"]["b"]}}))
            config = review_panel.load_config(base, user)
        self.assertEqual(config["defaultPreset"], "c")
        self.assertEqual(sorted(config["presets"]), ["a", "b", "c"])
        self.assertEqual(config["timeoutMinutes"], 45)

    def test_preset_precedence(self):
        self.assertEqual(review_panel.resolve_reviewers(CONFIG, env={})[0]["label"], "opus")
        self.assertEqual(review_panel.resolve_reviewers(CONFIG, env={"REVIEW_PANEL_PRESET": "b"})[0]["label"], "sol")
        self.assertEqual(
            review_panel.resolve_reviewers(CONFIG, preset="a", env={"REVIEW_PANEL_PRESET": "b"})[0]["label"], "opus"
        )
        with self.assertRaises(SystemExit):
            review_panel.resolve_reviewers(CONFIG, preset="missing", env={})

    def test_reviewer_specs_replace_preset(self):
        reviewers = review_panel.resolve_reviewers(
            CONFIG, specs=["codex:gpt-6-astra", "claude:claude-fable-5-1:fable"], env={}
        )
        self.assertEqual([(r["harness"], r["model"], r["label"]) for r in reviewers], [
            ("codex", "gpt-6-astra", "gpt-6-astra"),
            ("claude", "claude-fable-5-1", "fable"),
        ])
        for bad in (["gemini:x"], ["claude"], ["claude:m:a", "codex:n:a"]):
            with self.assertRaises(SystemExit):
                review_panel.resolve_reviewers(CONFIG, specs=bad, env={})


class CommandTest(unittest.TestCase):
    def test_claude_command_is_print_mode_with_read_only_allowlist(self):
        reviewer = {"label": "opus", "harness": "claude", "model": "claude-opus-5-5", "effort": "high"}
        command, mode = review_panel.build_command(reviewer, "/bin/claude", "PROMPT", Path("/o.md"), Path("/repo"))
        self.assertEqual(mode, "stdout")
        self.assertEqual(command[:4], ["/bin/claude", "-p", "--model", "claude-opus-5-5"])
        self.assertEqual(command[command.index("--permission-mode") + 1], "dontAsk")
        self.assertNotIn("bypassPermissions", command)
        self.assertIn("--strict-mcp-config", command)
        self.assertEqual(command[command.index("--setting-sources") + 1], "user,project,local")
        self.assertEqual(command[command.index("--tools") + 1], "Read,Grep,Glob,Bash")
        self.assertIn("Bash(gh pr view:*)", command)
        self.assertNotIn("Bash", command[command.index("--allowedTools") + 1 :])
        self.assertEqual(command[command.index("--effort") + 1], "high")
        self.assertEqual(command[-2:], ["--", "PROMPT"])

    def test_codex_command_is_read_only_exec_with_output_file(self):
        reviewer = {"label": "sol", "harness": "codex", "model": "gpt-6-sol"}
        command, mode = review_panel.build_command(reviewer, "/bin/codex", "PROMPT", Path("/o.md"), Path("/repo"))
        self.assertEqual(mode, "file")
        self.assertEqual(command[:4], ["/bin/codex", "exec", "-m", "gpt-6-sol"])
        self.assertEqual(command[command.index("-s") + 1], "read-only")
        self.assertEqual(command[command.index("-o") + 1], "/o.md")
        self.assertNotIn("-c", command)
        self.assertEqual(command[-2:], ["--", "PROMPT"])

    def test_child_env_drops_parent_session_identity(self):
        env = review_panel.child_env({
            "PATH": "/bin",
            "HOME": "/h",
            "CLAUDECODE": "1",
            "CLAUDE_CODE_SESSION_ID": "x",
            "CLAUDE_CODE_OAUTH_TOKEN": "t",
            "CONDUCTOR_SESSION_ID": "y",
            "CONDUCTOR_WORKSPACE_PATH": "/w",
            "CODEX_SANDBOX": "seatbelt",
        })
        self.assertEqual(
            env, {"PATH": "/bin", "HOME": "/h", "CLAUDE_CODE_OAUTH_TOKEN": "t", "CONDUCTOR_WORKSPACE_PATH": "/w", "CODEX_SANDBOX": "seatbelt"}
        )


def coderabbit_pr(**overrides):
    pr = {"state": "OPEN", "isDraft": False, "reviews": [], "comments": []}
    return {**pr, **overrides}


def commit_status(state, description=""):
    return {"context": "CodeRabbit", "state": state, "description": description}


def rabbit(body):
    return {"author": {"login": "coderabbitai"}, "body": body}


class CodeRabbitTest(unittest.TestCase):
    def classify(self, pr, status=None, waited=0):
        return review_panel.classify_coderabbit(
            pr, status, awaiting_since=1000, grace_seconds=600, clock=lambda: 1000 + waited
        )[0]

    def test_current_head_status_decides(self):
        self.assertEqual(self.classify(coderabbit_pr(), commit_status("pending", "Review in progress")), "pending")
        self.assertEqual(self.classify(coderabbit_pr(), commit_status("success", "Review completed")), "complete")
        self.assertEqual(self.classify(coderabbit_pr(), commit_status("success", "Review skipped")), "skipped")
        self.assertEqual(self.classify(coderabbit_pr(), commit_status("failure", "Review failed")), "failed")
        self.assertEqual(self.classify(coderabbit_pr(), commit_status("error")), "failed")

    def test_stale_skip_comment_does_not_override_running_status(self):
        pr = coderabbit_pr(comments=[rabbit("Review skipped: draft")])
        self.assertEqual(self.classify(pr, commit_status("pending")), "pending")

    def test_without_status(self):
        self.assertEqual(self.classify(coderabbit_pr(isDraft=True)), "not_triggered")
        self.assertEqual(self.classify(coderabbit_pr(state="MERGED")), "not_triggered")
        self.assertEqual(self.classify(coderabbit_pr(comments=[rabbit("Rate limit exceeded")])), "skipped")
        reviewed = coderabbit_pr(reviews=[rabbit("Actionable comments: 2")])
        self.assertEqual(self.classify(reviewed), "unverified_review")
        self.assertEqual(self.classify(coderabbit_pr(), waited=60), "pending")
        self.assertEqual(self.classify(coderabbit_pr(), waited=600), "not_started")


class ReviewerStatusTest(unittest.TestCase):
    def reviewer(self, tmp, pid=999999):
        return {"label": "r", "pid": pid, "output": f"{tmp}/r.md", "exitFile": f"{tmp}/r.exit"}

    def status(self, reviewer, alive=False):
        return review_panel.reviewer_status(reviewer, timeout_at=0, alive=lambda _: alive)["state"]

    def test_exit_file_decides_terminal_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            reviewer = self.reviewer(tmp)
            Path(reviewer["exitFile"]).write_text("0\n")
            self.assertEqual(self.status(reviewer), "failed")
            Path(reviewer["output"]).write_text("review")
            self.assertEqual(self.status(reviewer), "succeeded")
            Path(reviewer["exitFile"]).write_text("timeout")
            self.assertEqual(self.status(reviewer), "timed_out")

    def test_dead_process_without_exit_file_failed(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(self.status(self.reviewer(tmp)), "failed")

    def test_exit_written_during_liveness_probe_counts(self):
        with tempfile.TemporaryDirectory() as tmp:
            reviewer = self.reviewer(tmp)
            Path(reviewer["output"]).write_text("review")

            def exits_while_probed(_):
                Path(reviewer["exitFile"]).write_text("0")
                return False

            state = review_panel.reviewer_status(reviewer, timeout_at=0, alive=exits_while_probed)["state"]
            self.assertEqual(state, "succeeded")

    def test_liveness_requires_the_reviewer_wrapper(self):
        with tempfile.TemporaryDirectory() as tmp:
            exit_file = f"{tmp}/r.exit"
            process = subprocess.Popen(["/bin/sh", "-c", f"sleep 30; echo 0 > {exit_file}"])
            try:
                self.assertTrue(review_panel.reviewer_process_alive(self.reviewer(tmp, pid=process.pid)))
                other = {**self.reviewer(tmp, pid=process.pid), "exitFile": f"{tmp}/other.exit"}
                self.assertFalse(review_panel.reviewer_process_alive(other))
            finally:
                process.kill()
                process.wait()


class PortabilityTest(unittest.TestCase):
    def test_default_models_are_not_forced(self):
        for harness in ('claude', 'codex'):
            reviewer = {'label': harness, 'harness': harness}
            command, _ = review_panel.build_command(reviewer, '/bin/' + harness, 'PROMPT', Path('/o.md'), Path('/repo'))
            self.assertNotIn('--model', command)
            self.assertNotIn('-m', command)

    def test_unsafe_label_rejected_before_output_paths_are_constructed(self):
        for label in ('../escape', 'bad/name', '', 'space label'):
            with self.assertRaises(SystemExit):
                review_panel.resolve_reviewers(CONFIG, specs=['codex:model:' + label], env={})

    def test_standalone_review_contract_is_available(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = review_panel.resolve_review_skill(Path(tmp), 'review-pr')
            self.assertTrue(path.is_file())

    def test_base_drift_invalidates_same_head(self):
        original = {'headRefOid': 'a', 'baseRefOid': 'b', 'baseRefName': 'trunk'}
        self.assertTrue(review_panel.comparison_changed(original, {**original, 'baseRefOid': 'c'}))
        self.assertFalse(review_panel.comparison_changed(original, dict(original)))

    def test_foreign_bot_name_is_not_coderabbit(self):
        pr = coderabbit_pr(comments=[{'author': {'login': 'coderabbitai-imposter'}, 'body': 'Review complete'}])
        self.assertEqual(review_panel.coderabbit_comment_bodies(pr), [])

    def test_shipped_defaults_do_not_pin_model_versions(self):
        config = review_panel.load_config(user_config_path='/nonexistent')
        reviewers = review_panel.resolve_reviewers(config, env={})
        self.assertEqual({r['harness'] for r in reviewers}, {'claude', 'codex'})
        self.assertTrue(all(not r.get('model') for r in reviewers))


class CollectionTest(unittest.TestCase):
    def test_report_schema_rejects_missing_duplicate_and_malformed_blocks(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'review.md'
            for body in ('No bugs.', '```panel-findings\n{}\n```',
                         '```panel-findings\n[]\n```\n```panel-findings\n[]\n```',
                         '```panel-findings\n[{"line":true}]\n```'):
                path.write_text(body)
                with self.assertRaises(ValueError):
                    review_panel.read_findings(path)
            path.write_text('Coverage notes.\n```panel-findings\n[]\n```')
            self.assertEqual(review_panel.read_findings(path), [])

    def collect(self, tmp, *, base='base', dirty=False, valid=True, identity_error=False):
        root = Path(tmp)
        reviewer = {'label': 'r', 'output': str(root / 'r.md'), 'exitFile': str(root / 'r.exit')}
        Path(reviewer['output']).write_text('```panel-findings\n[]\n```' if valid else 'No bugs.')
        Path(reviewer['exitFile']).write_text('0')
        pr = {'url': 'https://github.com/example/widget/pull/1', 'headRefOid': 'head',
              'baseRefOid': 'base', 'baseRefName': 'trunk', 'mergeBase': 'ancestor'}
        manifest = {'pr': pr, 'repoRoot': tmp, 'startedAt': review_panel.now_iso(),
                    'timeoutMinutes': 45, 'coderabbitStartGraceMinutes': 2, 'reviewers': [reviewer]}
        (root / 'manifest.json').write_text(json.dumps(manifest))
        args = SimpleNamespace(run=tmp, max_wait=0, poll=1, coderabbit=False)
        current = {**pr, 'baseRefOid': base, 'state': 'OPEN'}
        with patch.object(review_panel, 'fetch_pr', return_value=current,
                          side_effect=SystemExit('deadline reached') if identity_error else None), \
             patch.object(review_panel, 'run', side_effect=['head', ' M file.py' if dirty else '']), \
             patch.object(review_panel, 'fetch_coderabbit_view') as bot, contextlib.redirect_stdout(io.StringIO()):
            code = review_panel.wait(args)
            bot.assert_not_called()
        return code, json.loads((root / 'status.json').read_text())

    def test_unknown_process_state_remains_pending(self):
        with tempfile.TemporaryDirectory() as tmp, \
             patch.object(review_panel, 'reviewer_status', side_effect=SystemExit('deadline reached')):
            code, report = self.collect(tmp)
        self.assertEqual(code, review_panel.EXIT_PENDING)
        self.assertFalse(report['done'])
        self.assertEqual(report['reviewers'][0]['state'], 'unavailable')

    def test_base_drift_is_detected_without_coderabbit(self):
        with tempfile.TemporaryDirectory() as tmp:
            code, report = self.collect(tmp, base='new-base')
        self.assertEqual(code, 0)
        self.assertTrue(report['comparisonChanged'])
        self.assertTrue(report['reviewerArtifactsComplete'])
        self.assertFalse(report['currentComparisonVerified'])

    def test_dirty_checkout_invalidates_completed_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            _, report = self.collect(tmp, dirty=True)
        self.assertFalse(report['currentComparisonVerified'])
        self.assertFalse(report['checkoutMatches'])

    def test_terminal_invalid_artifact_is_not_complete_coverage(self):
        with tempfile.TemporaryDirectory() as tmp:
            code, report = self.collect(tmp, valid=False)
        self.assertEqual(code, 0)
        self.assertFalse(report['reviewerArtifactsComplete'])
        self.assertEqual(report['reviewers'][0]['state'], 'invalid_output')
        self.assertTrue(report['coverageRequiresAdjudication'])

    def test_unavailable_identity_never_certifies_current_comparison(self):
        with tempfile.TemporaryDirectory() as tmp:
            _, report = self.collect(tmp, identity_error=True)
        self.assertFalse(report['currentComparisonVerified'])
        self.assertIsNone(report['comparisonChanged'])
        self.assertIn('deadline', report['identityError'])

    def test_subprocess_budget_uses_remaining_deadline(self):
        with patch.object(review_panel.time, 'monotonic', return_value=100), \
             patch.object(review_panel.subprocess, 'run', return_value=SimpleNamespace(returncode=0, stdout='{}')) as process:
            review_panel.gh_json(['pr', 'view'], deadline=101.5)
            self.assertEqual(process.call_args.kwargs['timeout'], 1.5)
            process.reset_mock()
            with self.assertRaises(SystemExit):
                review_panel.gh_json(['pr', 'view'], deadline=99)
            process.assert_not_called()

if __name__ == "__main__":
    unittest.main()
