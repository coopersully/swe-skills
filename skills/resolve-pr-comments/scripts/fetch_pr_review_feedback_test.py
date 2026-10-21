#!/usr/bin/env python3

import json
import subprocess
import unittest
from pathlib import Path
import sys
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))

import fetch_pr_review_feedback as feedback


class FakeGraphQLClient:
    def __init__(self):
        self.calls = []

    def graphql(self, query, variables):
        self.calls.append((query, dict(variables)))

        if "reviewThreads(first: 100" in query:
            return self._review_threads(variables)
        if "node(id: $threadId)" in query:
            return self._thread_comments(variables)
        if "comments(first: 100" in query:
            return self._pr_comments(variables)
        if "reviews(first: 100" in query:
            return self._reviews(variables)

        raise AssertionError(f"unexpected query: {query}")

    def _pr_comments(self, variables):
        after = variables.get("after")
        if after is None:
            return {
                "data": {
                    "repository": {
                        "pullRequest": {
                            "url": "https://github.com/example-org/widget/pull/123",
                            "comments": {
                                "pageInfo": {"hasNextPage": True, "endCursor": "comment-page-2"},
                                "nodes": [
                                    {
                                        "id": "IC_1",
                                        "author": {"login": "reviewer-a"},
                                        "authorAssociation": "MEMBER",
                                        "body": "Please also update the migration notes.",
                                        "createdAt": "2026-05-18T10:00:00Z",
                                        "url": "https://github.com/example-org/widget/pull/123#issuecomment-1",
                                    }
                                ],
                            },
                        }
                    }
                }
            }

        assert after == "comment-page-2"
        return {
            "data": {
                "repository": {
                    "pullRequest": {
                        "url": "https://github.com/example-org/widget/pull/123",
                        "comments": {
                            "pageInfo": {"hasNextPage": False, "endCursor": None},
                            "nodes": [
                                {
                                    "id": "IC_2",
                                    "author": {"login": "reviewer-b"},
                                    "authorAssociation": "MEMBER",
                                    "body": "Second page comment.",
                                    "createdAt": "2026-05-18T10:01:00Z",
                                    "url": "https://github.com/example-org/widget/pull/123#issuecomment-2",
                                }
                            ],
                        },
                    }
                }
            }
        }

    def _reviews(self, variables):
        return {
            "data": {
                "repository": {
                    "pullRequest": {
                        "url": "https://github.com/example-org/widget/pull/123",
                        "reviews": {
                            "pageInfo": {"hasNextPage": False, "endCursor": None},
                            "nodes": [
                                {
                                    "id": "PRR_1",
                                    "state": "CHANGES_REQUESTED",
                                    "author": {"login": "reviewer-c"},
                                    "authorAssociation": "MEMBER",
                                    "body": "Please address the edge cases I noted inline.",
                                    "createdAt": "2026-05-18T10:02:00Z",
                                    "submittedAt": "2026-05-18T10:03:00Z",
                                    "url": "https://github.com/example-org/widget/pull/123#pullrequestreview-1",
                                },
                                {
                                    "id": "PRR_2",
                                    "state": "APPROVED",
                                    "author": {"login": "reviewer-d"},
                                    "authorAssociation": "MEMBER",
                                    "body": "",
                                    "createdAt": "2026-05-18T10:04:00Z",
                                    "submittedAt": "2026-05-18T10:05:00Z",
                                    "url": "https://github.com/example-org/widget/pull/123#pullrequestreview-2",
                                },
                            ],
                        },
                    }
                }
            }
        }

    def _review_threads(self, variables):
        return {
            "data": {
                "repository": {
                    "pullRequest": {
                        "url": "https://github.com/example-org/widget/pull/123",
                        "reviewThreads": {
                            "pageInfo": {"hasNextPage": False, "endCursor": None},
                            "nodes": [
                                {
                                    "id": "PRRT_1",
                                    "isResolved": False,
                                    "isOutdated": False,
                                    "path": "apps/api/example.ts",
                                    "line": 42,
                                    "comments": {
                                        "pageInfo": {"hasNextPage": True, "endCursor": "thread-comment-page-2"},
                                        "nodes": [
                                            {
                                                "id": "PRRC_1",
                                                "author": {"login": "reviewer-e"},
                                                "authorAssociation": "MEMBER",
                                                "body": "This should guard against undefined.",
                                                "createdAt": "2026-05-18T10:06:00Z",
                                                "url": "https://github.com/example-org/widget/pull/123#discussion_r1",
                                            }
                                        ],
                                    },
                                },
                                {
                                    "id": "PRRT_2",
                                    "isResolved": True,
                                    "isOutdated": False,
                                    "path": "apps/api/resolved.ts",
                                    "line": 7,
                                    "comments": {
                                        "pageInfo": {"hasNextPage": False, "endCursor": None},
                                        "nodes": [
                                            {
                                                "id": "PRRC_3",
                                                "author": {"login": "reviewer-f"},
                                                "authorAssociation": "MEMBER",
                                                "body": "Already done.",
                                                "createdAt": "2026-05-18T10:08:00Z",
                                                "url": "https://github.com/example-org/widget/pull/123#discussion_r3",
                                            }
                                        ],
                                    },
                                },
                            ],
                        },
                    }
                }
            }
        }

    def _thread_comments(self, variables):
        assert variables["threadId"] == "PRRT_1"
        assert variables["after"] == "thread-comment-page-2"
        return {
            "data": {
                "node": {
                    "comments": {
                        "pageInfo": {"hasNextPage": False, "endCursor": None},
                        "nodes": [
                            {
                                "id": "PRRC_2",
                                "author": {"login": "author"},
                                "authorAssociation": "MEMBER",
                                "body": "Fixed in latest push.",
                                "createdAt": "2026-05-18T10:07:00Z",
                                "url": "https://github.com/example-org/widget/pull/123#discussion_r2",
                            }
                        ],
                    }
                }
            }
        }


class FetchPrReviewFeedbackTest(unittest.TestCase):
    def test_normalize_comment_includes_graphql_actor_type(self):
        item = feedback.normalize_comment(
            {
                "id": "C1",
                "author": {"login": "coderabbitai", "__typename": "Bot"},
                "authorAssociation": "NONE",
                "body": "Finding",
                "createdAt": "2026-08-15T00:00:00Z",
                "url": "https://example.test/comment",
            }
        )

        self.assertEqual(item["authorType"], "Bot")

    def test_normalize_comment_preserves_human_actor_type(self):
        item = feedback.normalize_comment(
            {
                "id": "C2",
                "author": {"login": "human", "__typename": "User"},
                "authorAssociation": "MEMBER",
                "body": "Looks good",
                "createdAt": "2026-08-15T00:00:00Z",
                "url": "https://example.test/comment-human",
            }
        )

        self.assertEqual(item["authorType"], "User")

    def test_normalize_comment_defaults_missing_actor_type_to_none(self):
        item = feedback.normalize_comment(
            {
                "id": "C3",
                "author": None,
                "authorAssociation": "NONE",
                "body": "Deleted author",
                "createdAt": "2026-08-15T00:00:00Z",
                "url": "https://example.test/comment-missing-author",
            }
        )

        self.assertIsNone(item["authorType"])

    def test_normalized_review_surfaces_include_actor_type(self):
        comment = {
            "id": "C4",
            "author": {"login": "reviewer", "__typename": "User"},
            "authorAssociation": "MEMBER",
            "body": "Inline finding",
            "createdAt": "2026-08-15T00:00:00Z",
            "url": "https://example.test/comment-thread",
        }

        thread = feedback.normalize_review_thread(
            {
                "id": "T1",
                "isResolved": False,
                "isOutdated": False,
                "path": "example.py",
                "line": 1,
                "comments": {"nodes": [comment]},
            }
        )
        pr_comment = feedback.normalize_pr_comment(comment)
        review_summary = feedback.normalize_review_summary(
            {
                "id": "R1",
                "state": "APPROVED",
                "author": {"login": "reviewer", "__typename": "User"},
                "authorAssociation": "MEMBER",
                "body": "Approved",
            }
        )

        self.assertEqual(thread["authorType"], "User")
        self.assertEqual(thread["comments"][0]["authorType"], "User")
        self.assertEqual(pr_comment["authorType"], "User")
        self.assertEqual(review_summary["authorType"], "User")

    def test_original_finding_survives_paginated_author_reply(self):
        result = feedback.fetch_review_feedback(FakeGraphQLClient(), "example-org", "widget", 123)
        thread = next(item for item in result["items"] if item["kind"] == "review_thread")
        self.assertEqual(thread["originalComment"]["id"], "PRRC_1")
        self.assertEqual(thread["originalComment"]["body"], "This should guard against undefined.")
        self.assertEqual(thread["latestComment"], thread["comments"][-1])
        self.assertNotEqual(thread["originalComment"]["id"], thread["latestComment"]["id"])
        # Existing consumers keep their latest-activity view; the request is explicit.
        self.assertEqual(thread["body"], thread["latestComment"]["body"])
        self.assertEqual(thread["url"], thread["latestComment"]["url"])

    def test_empty_thread_has_no_invented_original_or_latest_comment(self):
        thread = feedback.normalize_review_thread({
            "id": "empty", "isResolved": False, "isOutdated": False,
            "comments": {"nodes": []},
        })
        self.assertIsNone(thread["originalComment"])
        self.assertIsNone(thread["latestComment"])
        self.assertEqual(thread["comments"], [])

    def test_fetches_all_review_surfaces_and_normalizes_work_queue(self):
        client = FakeGraphQLClient()

        result = feedback.fetch_review_feedback(client, "example-org", "widget", 123)

        self.assertEqual(result["repository"], {"owner": "example-org", "name": "widget"})
        self.assertEqual(result["pullRequest"]["number"], 123)
        self.assertEqual(result["counts"]["prComments"], 2)
        self.assertEqual(result["counts"]["reviewSummaries"], 1)
        self.assertEqual(result["counts"]["unresolvedReviewThreads"], 1)
        self.assertEqual(result["counts"]["items"], 4)

        kinds = [item["kind"] for item in result["items"]]
        self.assertEqual(kinds, ["review_thread", "pr_comment", "pr_comment", "review_summary"])

        thread = result["items"][0]
        self.assertTrue(thread["canResolve"])
        self.assertEqual(thread["threadId"], "PRRT_1")
        self.assertEqual(thread["path"], "apps/api/example.ts")
        self.assertEqual(thread["line"], 42)
        self.assertEqual(len(thread["comments"]), 2)

        self.assertNotIn("PRRT_2", [item.get("threadId") for item in result["items"]])
        self.assertTrue(any(call[1].get("after") == "comment-page-2" for call in client.calls))
        self.assertTrue(any(call[1].get("after") == "thread-comment-page-2" for call in client.calls))

    def test_include_resolved_keeps_resolved_threads(self):
        client = FakeGraphQLClient()

        result = feedback.fetch_review_feedback(client, "example-org", "widget", 123, include_resolved=True)

        thread_ids = [item.get("threadId") for item in result["items"] if item["kind"] == "review_thread"]
        self.assertEqual(thread_ids, ["PRRT_1", "PRRT_2"])
        self.assertEqual(result["counts"]["resolvedReviewThreads"], 1)

    def test_tags_known_generated_status_comments_as_likely_noise(self):
        item = feedback.normalize_pr_comment(
            {
                "id": "IC_noise",
                "author": {"login": "github-actions"},
                "authorAssociation": "NONE",
                "body": "Release notes tracked -- do not delete this comment. <!-- slack-release-notes-msg -->",
                "createdAt": "2026-05-18T10:09:00Z",
                "url": "https://github.com/example-org/widget/pull/123#issuecomment-noise",
            }
        )

        self.assertTrue(item["isLikelyNoise"])
        self.assertEqual(item["noiseReason"], "release_notes_tracking")

    def test_graphql_client_raises_script_error_for_timeout(self):
        client = feedback.GhGraphQLClient()

        with mock.patch("subprocess.run", side_effect=subprocess.TimeoutExpired(["gh"], 30)):
            with self.assertRaisesRegex(feedback.ScriptError, "timed out after 30s"):
                client.graphql("query { viewer { login } }", {})

    def test_graphql_client_raises_script_error_for_graphql_errors(self):
        client = feedback.GhGraphQLClient()
        completed = subprocess.CompletedProcess(
            ["gh", "api", "graphql"],
            0,
            stdout=json.dumps({"errors": [{"message": "Could not resolve to a PullRequest"}]}),
            stderr="",
        )

        with mock.patch("subprocess.run", return_value=completed):
            with self.assertRaisesRegex(feedback.ScriptError, "gh api graphql returned errors: Could not resolve"):
                client.graphql("query { viewer { login } }", {})

    def test_pull_request_normalizes_null_data_shape(self):
        with self.assertRaisesRegex(feedback.ScriptError, "unexpected GraphQL response shape"):
            feedback.pull_request({"data": None})

    def test_fetch_thread_comments_normalizes_null_node_shape(self):
        class NullNodeClient:
            def graphql(self, query, variables):
                return {"data": {"node": None}}

        with self.assertRaisesRegex(feedback.ScriptError, "unexpected GraphQL thread response shape"):
            feedback.fetch_thread_comments(NullNodeClient(), "PRRT_1", "next-page")


if __name__ == "__main__":
    unittest.main()
