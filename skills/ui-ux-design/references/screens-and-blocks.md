# Designing screens from shared blocks

Official starting points: [blocks](https://ui.shadcn.com/blocks), [components](https://ui.shadcn.com/docs/components), [charts](https://ui.shadcn.com/charts), [CLI](https://ui.shadcn.com/docs/cli). The compositions below are local design guidance; they are not claims that each named product block ships as a shadcn registry item.

## Establish the task and reuse boundary

For substantial screen design, apply the [design principles and rubric](design-principles.md), including its disclosure decisions and story/state coverage. Keep essential task information visible and evaluate the complete interaction; a sparse initial view is not sufficient evidence of simplicity.

Identify the main user task, the data needed to decide, and the expected result. Use the request and neighboring screens to resolve routine choices. For a substantial screen, briefly map shell → blocks → actions → states. This can stay in working notes; a small change does not need a design artifact.

Inspect existing route layouts, domain components, UI packages, and similar screens before drawing a new arrangement. A shared page header or DataTable already in the project is usually a better starting point than the newest demo. Reuse its spacing, filter placement, action hierarchy, terminology, and mobile behavior.

Search official blocks by task/category with the project's runner, for example `shadcn@latest search @shadcn -q "login"`. Inspect search results and source through `view`; add only verified item names. Login/signup, sidebar, and dashboard blocks are useful starting families. Availability differs by base/version. Do not infer a registry item's existence from a plausible name.

## Layers and ownership

| Layer | Owns | Avoid |
| --- | --- | --- |
| Theme | Semantic colors, typography system, radius, shared visual scales, dark mode | Screen-specific colors and a second global CSS theme |
| Primitive | Accessible interaction and reusable visual variants: Button, Field, Dialog | API calls, domain-specific statuses, route assumptions |
| Shared product block | Repeated task structure: toolbar, settings row, record header, status badge, date picker | A copy per page or a universal component with dozens of boolean switches |
| Screen | Data, business operations, state ownership, block order and layout | Recreating primitive markup or patching every child with selectors |

Extract when a pattern already repeats or is clearly the project's shared convention. Reuse the closest abstraction before introducing another. A useful block has meaningful inputs, handles its relevant states, and renders the same structure wherever used. Keep context-specific text/data as props or domain configuration. Do not centralize unrelated copy solely because two strings happen to match.

## Common screen compositions

| Screen | Starting composition | Important decisions |
| --- | --- | --- |
| Record index | Shared shell/header + filter toolbar + DataTable or Item list + Pagination | Primary create action, search/filter ownership, row selection scope, no-results versus empty/error |
| Dashboard | Sidebar shell + concise header + purposeful summary cards + Chart blocks + recent activity/table | Metrics that support a decision, periods/units, truthful comparisons, chart alternatives |
| Settings | Shared shell + section navigation/Tabs where appropriate + FieldGroup sections + actions | Immediate versus explicit Save, disabled/permission states, unsaved changes, separate dangerous actions |
| Create/edit form | Page or short Dialog/Sheet + FieldSet sections + shared action footer | Useful defaults, required/optional fields, inline errors, preserved input, real pending/success |
| Detail page | Record header/actions + status/metadata block + grouped detail sections + related data/activity | Identity, next action, disclosure depth, edit scope, deep links |
| Authentication | Official/project login/signup block + labeled fields + supported providers/recovery | Autocomplete/paste, clear failure, no invented security claims or unsupported providers |
| Onboarding | Short form or Questionnaire + real progress + back/skip/submit controls | Only necessary information, optional steps, persistence, return path |
| Search | Labeled search control + filters + result list + result count/pagination | Query retention, loading versus zero matches, clear filters, navigable results |
| Conversation | Header + MessageScroller/Message/Bubble + composer + Attachment/Marker as needed | Draft preservation, streaming focus/scroll, send/retry/stop semantics |
| Marketing/product site | Appropriate official or approved registry sections + NavigationMenu/links + repeated CTA treatment | Actual product claims, one clear conversion task, accessible media; no dashboard-card layout by reflex |

## Layout and hierarchy

Use one clear main content heading and sensible section hierarchy. Prioritize the main decision and action; do not create a title, subtitle, eyebrow, icon tile, and help banner for every block. Use Card only when a distinct surface improves grouping. Plain sections, Item rows, and whitespace can express structure more clearly.

Let content determine sensible widths. Use the project's page gutters, content max width, column grid, spacing scale, and density. Prefer wrapping and stacking before shrinking text or controls. Keep related fields together; two columns are useful for short related inputs, not every pair of fields. Preserve reading/focus order when grids rearrange.

Reuse the same task body when Dialog becomes Drawer on mobile. Avoid duplicate hidden forms and duplicate IDs. Keep actions reachable above an on-screen keyboard and inside scrollable overlays. Sticky headers/footers must not cover focused content or the final rows. For dense data, use intentional column priority, accessible overflow, or a well-designed alternate layout rather than deleting important values.

## States belong to the block

For each changed block, cover only states that can actually occur:

- Loading: Skeleton for predictable content, Spinner for indeterminate actions; keep stable context.
- Empty first use: honest absence plus a supported next step.
- No matching results: retain query/filters and offer an appropriate way to change them.
- Error: identify the affected task and provide a real recovery path; do not render empty data as if the request succeeded.
- Pending mutation: show what's in progress, prevent harmful duplicate requests, preserve input/context.
- Disabled or unavailable: communicate the reason when users need it; tooltips alone are insufficient for essential guidance.
- Success: make the changed result visible; add concise feedback only if users otherwise cannot tell.

## Refinement examples

- Several buttons have bespoke blue classes: map the brand to the existing primary theme pair or use the correct shared variant; don't repair each button separately.
- One compact toolbar needs smaller buttons: use the supported size or a shared toolbar variant; don't shrink all Buttons globally.
- Every settings row uses separate flex markup: reuse the established settings block or compose one from Field's horizontal/responsive orientation.
- Repeated “Active” spans use different greens: create or reuse one domain StatusBadge mapping, backed by existing variants or semantic status tokens.
- A page has repeated explanatory subtitles: remove descriptions that restate the heading; keep only consequences, constraints, or scope users need.

## Completion

Review the actual rendered task path and relevant states at narrow and wide widths. Check the main action, block reuse, token consistency, long text, keyboard operation, and copy. Run focused lint/type/build checks available in the project. If a shared primitive changes, check representative consumers; do not launch a wholesale redesign or new testing platform for a local request.
