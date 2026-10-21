---
name: ui-ux-design
description: Design, build, refine, or review web UI/UX using Tailwind and shadcn/ui. Apply to screens, layouts, forms, navigation, dashboards, shared components, themes, accessibility, and in-product copy. Prioritize existing shared blocks, official shadcn components, semantic styling, and concise UX writing. Use when the project already uses this stack or the user selects it; preserve other established design systems.
---

# UI/UX design with shadcn

Build coherent screens from shared blocks and shadcn components. Preserve the project's visual language, make the main task obvious, and give every element a useful job. This is an opinionated, project-independent design workflow built on the bundled official shadcn skill. If a project uses another design system, apply the UX principles through its existing components instead of installing or migrating to shadcn.

## Design standard

Aim for interfaces whose structure, next action, and response feel predictable and intentional. Resolve complexity through clear concepts and behavior before reducing visible controls. Preserve the information needed to make a sound decision; progressive disclosure must not conceal essential actions, active settings, consequences, or recovery.

For a new screen, substantial refinement, or design review, read [design principles and rubric](references/design-principles.md). It defines the brand-independent standard, disclosure decisions, story/state coverage, and evidence-based review criteria. Apply only relevant checks to a small change; do not require a scorecard or process artifact for routine edits.

Use consistent concepts and shared components while adapting density and interaction to the task, device, and user. Preserve useful personality and expert capability. Evaluate the full interaction and credible failure paths, not only the empty or ideal screenshot.

## Start with the actual project

For review-only work, inspect and report without editing files or installing packages. For a design-only deliverable, use the existing source and documentation without running package tools. Implementation requests authorize relevant local edits; external publication, deployment, or messages require their own scope.

Inspect the applicable project instructions, `components.json`, package versions and lockfile, global theme CSS, installed UI components, shared blocks, and a representative neighboring screen. Identify the framework, primitive base, aliases, icon library, form library, and existing copy conventions. A design-only request needs the same component reasoning, but no package installation.

When shadcn discovery is needed for the change, get project context with the project's runner: `npx shadcn@latest info --json`, `pnpm dlx shadcn@latest info --json`, or `bunx --bun shadcn@latest info --json`. Treat this as an explicit command; the archived upstream skill's shell interpolation is not automatic Codex context. Reuse context until the project or configuration changes. A label-only or similarly local edit can rely on the installed source and existing context; do not run package discovery just to satisfy a checklist. If the CLI is unavailable, inspect the files directly and state any material uncertainty.

Fetch the official docs and examples for components being introduced, composed, or behaviorally changed. The CLI's `docs <names...>` returns URLs to read; a URL alone is not documentation. Prefer the detected base's docs and check the installed source before using any API. Follow [project compatibility](references/project-compatibility.md). Do not migrate the base, framework, Tailwind, dependencies, or theme just to make a small design change.

## Shared blocks are the default

Use this order:

1. Existing project screen shell, shared block, or domain component that meets the need.
2. An official shadcn block from `@shadcn`, adapted to the project's theme and conventions.
3. A reusable composition of installed or official shadcn primitives.
4. A project-approved community registry item when the official collection has a real gap.
5. New custom behavior only for an unmet product need, built on appropriate accessible primitives.

This skill prefers official shadcn as the default registry when no project or user preference overrides it. Do not ask which registry to use for ordinary blocks. Search and inspect block source before installing; preview modifications to existing files and preserve local changes. Do not add every component or copy an entire demonstration application for one screen.

Compose screens as a shared shell plus task-sized blocks: page header/actions, filter toolbar, data region, settings section, form section, or detail panel. Reuse existing blocks before extracting new ones. Keep business operations and data fetching outside generic UI primitives. See [screen composition](references/screens-and-blocks.md).

## Shared styling is the default

- Use built-in `variant`, `size`, orientation, and composition APIs first. At call sites, use Tailwind for layout and responsiveness; keep component appearance in shared variants and theme tokens.
- Fix a repeated visual problem at its shared owner. Inspect affected consumers and verify representative uses. A contextual fix belongs in the relevant block; do not change a global primitive to satisfy only one page.
- Do not accumulate per-screen color, radius, type, height, or padding patches, arbitrary selector overrides, `!important`, manual overlay z-index escalations, or copied component forks.
- Use semantic surface/foreground pairs. Preserve the selected shadcn style, brand mapping, typography, spacing, radius, and dark-mode system. Do not create a parallel theme.
- Prefer `gap-*`, `size-*` for equal dimensions, and the project's existing `cn` utility. Keep truncation away from essential instructions and actions.
- A documented sizing or CSS-variable extension is valid when used through the shared block or variant that owns that need. Shared reuse does not forbid a legitimate new variant.

Read [themes, colors, and action hierarchy](references/themes-and-actions.md) for styling or variant decisions, and the relevant bundled [styling rules](vendor/shadcn/rules/styling.md) and [composition rules](vendor/shadcn/rules/composition.md) for implementation.

## Choose components by behavior

Read the relevant category in the [component index](references/component-index.md); it covers the complete researched catalog and links each component to official documentation.

- [Forms and selection](references/components-forms.md): fields, controls, choices, dates, and questionnaires.
- [Actions and navigation](references/components-navigation.md): buttons, menus, tabs, links, and sidebar.
- [Overlays and feedback](references/components-feedback.md): dialogs, sheets, popovers, alerts, empty/loading/status states.
- [Layout and data](references/components-data.md): cards, items, tables, charts, disclosure, media, and typography.
- [Conversation components](references/components-conversation.md): messages, bubbles, attachments, markers, and transcript scrolling.

Use a form control for an answer, a toggle for pressed state, tabs for panels, navigation links for destinations, and menus for commands. A small option count alone does not make a `ToggleGroup` appropriate. Use documented component slots; optional slots do not require invented content. A Card does not need a description or footer when neither serves the task.

## UX copywriting

Read [UX copywriting](references/ux-copywriting.md) when adding or revising visible text, labels, icon actions, empty states, errors, or confirmations.

Lead with the useful information. Use concise, specific language and consistent product terms. Include copy only when it identifies something, guides an action, resolves ambiguity, communicates a meaningful state, or explains a consequence or recovery. Do not fill every subtitle, tooltip, card description, success toast, or helper slot.

Name actions by their outcome. Prefer text for unfamiliar or consequential actions; use icon-only controls for familiar, contextually clear actions with an accessible name. Color and icons reinforce meaning; they do not replace necessary labels or consequences. Preserve real requirements, instructions, and material consequences even when shortening copy.

## Accessibility and verification

Target WCAG 2.2 AA and the actual primitive's interaction contract. Read [accessibility and verification](references/accessibility.md) when building interactive UI or reviewing a screen. Retain labels, names, semantic grouping, focus behavior, keyboard operation, readable contrast, and a meaningful recovery path. Using shadcn does not establish whole-screen accessibility by itself.

Cover the relevant loading, empty, populated, error, disabled, pending, and success states. Check narrow layouts, long content, keyboard use, and light/dark themes where supported. Run focused project checks and inspect the rendered result when possible. Report what was checked and any unverified behavior; do not claim accessibility conformance from automated checks alone.

Keep the work proportional. Implement small, clear requests directly; do not require a design document, user interviews, separate approval, or a broad refactor for a local change. For a larger screen, a short task/block/state outline is usually sufficient. The user’s current requirements govern the design.

## Upstream reference and freshness

The [official skill snapshot](vendor/shadcn/upstream-skill.md), [CLI reference](vendor/shadcn/cli.md), and [theming reference](vendor/shadcn/customization.md) provide deeper implementation detail. Load only relevant references. Apply the explicit local refinements in [project compatibility](references/project-compatibility.md), especially where upstream examples are abbreviated or lag newer APIs.

See [sources and provenance](references/sources.md) for the pinned upstream commit, licensing, research sources, and update procedure. Recheck current official docs for the task instead of treating this snapshot as a frozen API specification.
