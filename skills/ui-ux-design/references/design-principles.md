# Intentional interface design

A brand-independent standard for clear, progressively disclosed interfaces. Use it for new screens, substantial refinements, and design reviews. It complements the [screen composition](screens-and-blocks.md), [theme/action](themes-and-actions.md), [copy](ux-copywriting.md), and [accessibility](accessibility.md) guides. It does not prescribe a font, palette, radius, or Apple-like visual skin.

## Research foundation

Research checked 2026-09-30. These are attributed observations; the rubric and operational rules below are our synthesis, not an official Apple, Ive, or Lu scoring system.

| Source | Useful principle | Application here |
| --- | --- | --- |
| [Jony Ive, first-hand Dazed interview](https://origin.dazeddigital.com/artsandculture/article/33692/1/discussing-design-with-the-man-behind-your-iphone) | Apparent simplicity can mask a complicated core. His goal of perceived inevitability comes from resolving the underlying architecture and details together. | Simplify the concepts and workflow before removing visual elements. |
| [Ryo Lu's journal](https://ryo.lu/journal), especially “no opinion is opinionated” (2026-04-30), “on subtraction” (2026-01-26), and “consistency ≠ uniformity” (2025-12-04) | A few durable concepts can support many workflows. Accumulation can weaken coherence. Consistent rules need not produce identical interfaces across contexts. | Reuse meaningful primitives, preserve depth, and adapt presentation to the work. |
| [Apple, Design foundations from idea to interface, WWDC25](https://developer.apple.com/videos/play/wwdc2025/359/) | Structure, navigation, familiar components, and hierarchy help people understand their location and available actions. | Make orientation and action clear; reveal supporting detail with continuity. |
| [Apple, Principles of great design, WWDC26](https://developer.apple.com/videos/play/wwdc2026/250/) | Purpose, agency, forgiveness, flexibility, and craft matter alongside simplicity. A minimal surface can still be difficult to use. | Judge task completion, control, recovery, and responsiveness alongside appearance. |
| [Jakob Nielsen, Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/) | Defer specialized options while keeping their access discoverable. Progressive disclosure differs from forcing everyone through sequential steps. | Choose disclosure by task relevance; keep interdependent decisions together. |

Apple's strongest transferable lesson is coordinated decision-making across structure, interaction, presentation, and implementation. This is our interpretation of the guidance above, not evidence that every Apple interface succeeds or that one designer deserves sole credit. Familiar conventions also contribute to what feels intuitive; validate new concepts with the intended users.

## The governing question

Can someone understand the situation, take the intended action, predict its effect, and recover from a mistake without reconstructing how the software works?

An interface feels inevitable when its organization and response match that person's expectations. Evaluate this through use. A tasteful screenshot or a designer's confidence is insufficient evidence.

## Principles for decisions

1. **Start with the job.** Name the outcome and the information needed to reach it. A screen may support several legitimate tasks, but their relationships and priorities should be clear. Do not impose a conversion funnel on an exploration or expert workspace.
2. **Reduce concepts before controls.** Give the same object one identity and vocabulary across views. If two panels are views of the same entity, consider one shared model with distinct views instead of introducing another product concept. Keep domain distinctions that genuinely affect behavior.
3. **Make the ordinary path direct.** Useful defaults reduce setup; they must be visible or inspectable when they affect the result. Do not guess sensitive recipients, permissions, payments, or irreversible choices. An empty prompt or blank canvas is not a simpler default when the user needs orientation.
4. **Reveal depth at the point of need.** Let secondary choices follow a recognizable question or object. Opening detail should feel like examining the same thing more closely, with a clear return path and retained state.
5. **Spend attention deliberately.** Establish emphasis through grouping, order, type, spacing, and contrast. Give each competing badge, border, icon, subtitle, and animation a reason to exist. Add information when it removes uncertainty. Dense work can be clear; excessive whitespace can obstruct comparison.
6. **Keep the user in control.** Make effects and scope visible, preserve useful work, and support correction. Favor real Undo for safely reversible actions and explicit confirmation for consequential irreversible ones. Do not invent reversibility or interrupt harmless actions repeatedly.
7. **Design the transition and the failure.** Specify what happens after activation, while work is pending, when it completes, and when the result is uncertain. Keep honest distinctions between empty, unavailable, failed, pending, and completed.
8. **Let craft support the work.** Align details, prevent jumps, respond promptly, and use motion to clarify relationships or feedback. Keep animation interruptible and respect motion preferences. Personality and delight are welcome when they fit the product and do not delay work or compete with comprehension.
9. **Adapt without fragmenting.** Keep shared meaning, state, terminology, and component contracts. Adjust density and arrangement for touch, pointer, keyboard, screen size, and expertise. Reuse does not require a phone and a dense desktop tool to have identical layouts.

## Progressive disclosure decisions

For each proposed hidden element, ask: who needs it, for which decision, how often, what happens if it is missed, and how will that person find it? Use evidence from the product when available; label assumptions instead of inventing frequency statistics.

| Placement | Belongs here | shadcn implementation direction |
| --- | --- | --- |
| Visible in the main task | Identity, current scope/state, likely next action, required inputs, information needed for comparison or consent | Shared header, Field, Table/Item, restrained status text/Badge |
| Contextual detail | Record detail, occasional row commands, relevant supporting information, additional filters | Labeled expansion, Popover, Sheet, or DropdownMenu according to behavior |
| Advanced configuration | Infrequent technical tuning with a safe ordinary default | Clearly labeled Collapsible/Accordion or settings section; summarize meaningful overrides |
| Recovery when relevant | Invalid input, failed save, permission change, conflicting edits, incomplete work | Persistent inline FieldError/Alert or appropriate review surface; may supersede the ordinary hierarchy |

Recovery is triggered by state, not buried as a permanent fourth level. Do not build a four-level menu from this table.

**Keep visible:** the main task action, active filters or scope that explain the current results, material costs/consequences, required consent, and blocking errors. Keep side-by-side information visible when users must compare or repeatedly change it. A critical low-frequency warning can deserve more visibility than a common convenience.

**Make hidden depth findable:** use a specific trigger label, an affordance appropriate to the interaction, and enough summary to predict what opens. Show a selected count or summary when closed controls still affect the result. Use overflow menus for secondary commands; they are not a generic home for all content and actions.

**Preserve continuity:** keep edits and selections when detail closes, unless the product explicitly communicates discard. Retain focus and a logical return location. Reveal hidden validation errors and focus their control appropriately. Do not auto-collapse a region the user is editing. Avoid nested overlays or repeated “More” steps; if depth keeps growing, reconsider the grouping or use a dedicated page.

**Preserve expert access:** common repeated actions may deserve direct controls, shortcuts, saved views, or bulk operations. Keep discoverable alternatives to shortcuts, gestures, hover, and context menus. Do not repeatedly force experienced users through onboarding or explanatory layers.

**Choose staged flows deliberately:** use a wizard when steps have a genuine order and can be understood independently. Keep progress, Back, entered answers, and final consequences available. If users must repeatedly compare or revise earlier choices, a single coherent workspace may be easier than more steps.

## Story and state coverage

Treat “every user story and edge case” as systematic coverage of the supported experience, with remaining uncertainty recorded. Do not promise exhaustive coverage of every imaginable situation or implement hypothetical features to fill a matrix.

For each meaningful supported story, establish actor/permissions, goal, starting condition, action, visible response, result, and recovery. Reuse existing requirements and tests. For substantial new flows, a short matrix can help; for a local change, inspect only affected stories and adjacent states.

| Dimension | Credible cases to consider | Required design decision |
| --- | --- | --- |
| Experience | First use, returning use, repeated expert work | Orientation without repeated obstruction; direct access to frequent work |
| Role and access | Viewer/editor, denied access, permission revoked mid-task | Truthful available actions and recovery without exposing restricted data |
| Data volume | Zero, one, many, very large collections | Distinct empty/no-match/error states; usable scanning, paging, or search |
| Content | Long names, missing images, unusual values, localization, RTL | Stable layout and full access to meaningful content |
| Requests | Slow response, timeout, offline, stale cache, retry | Retained work, honest status, and a supported next action |
| Mutations | Double activation, failure, partial bulk success, unknown completion | Clear scope and outcome; safe duplicate/retry behavior based on the real backend |
| Concurrency | Another user edits/deletes an object; stale version | Visible conflict or disappearance handling without silent data loss |
| Continuity | Back, refresh, deep link, interrupted session, expired login | Defined persistence, return destination, and draft recovery where supported |
| Reversibility | Cancel, dismissal, Undo, irreversible change | Clear distinction between closing, discarding, saving, and committing |
| Input and access | Keyboard, touch, pointer, screen reader, zoom, reduced motion | Equivalent task completion with usable focus, naming, layout, and feedback |

Prioritize common paths and high-consequence failures, then representative interactions between dimensions. Example: bulk edit + partial permission loss + a retry deserves attention even if each state works separately. Do not test every Cartesian combination by reflex. If behavior depends on unavailable product/backend guarantees, record the gap and avoid promising it in the UI.

## Review rubric

Use for a requested design review or a substantial screen/flow. It is a local decision aid, not a scientifically validated usability score. Small changes need only relevant checks. Evaluate the implemented interaction when available, and distinguish source inspection, prototype evidence, and observed use.

| Dimension | Passing question | Evidence to examine |
| --- | --- | --- |
| Purpose and orientation | Can the intended user identify the object, scope, and plausible next action? | Initial view, navigation labels, task walkthrough |
| Conceptual coherence | Do the same objects and actions behave consistently across views? | Neighboring screens, terminology, shared blocks, actual state ownership |
| Disclosure and depth | Can users find secondary power without losing essential decision information? | Discovery path, active-setting summaries, open/close behavior, expert task |
| Hierarchy and density | Does attention follow task importance, with enough information for comparison? | Real content at narrow/wide sizes; primary and supporting actions |
| Copy and semantics | Do labels predict effects, and does every explanation add useful information? | Labels, errors, status, icon names, instructions and consequences |
| Feedback and continuity | Does every action produce a truthful response while preserving context/work? | Pending, success, failure, Back/refresh, uncertain-result handling |
| Agency and recovery | Can users correct, cancel, or recover with a clear understanding of scope? | Destructive decisions, draft behavior, retry/Undo, permission/conflict paths |
| Accessibility and adaptation | Can the task be completed through supported inputs and assistive settings? | Keyboard/focus, semantics, contrast, reflow, touch, relevant screen-reader checks |
| Craft and restraint | Do details reinforce confidence without delay, jitter, duplication, or decorative competition? | Transitions, loading stability, shared variants/tokens, real interaction responsiveness |

Optional rating per relevant dimension:

- **0 — Broken:** the supported task fails, misleads, excludes, or risks unintended loss.
- **1 — Friction:** possible to complete, but requires guessing, repeated effort, or avoidable recovery.
- **2 — Sound:** explicit behavior and relevant implementation checks support the criterion; record the evidence and limits.
- **3 — Demonstrated:** representative observed use supports the criterion across the relevant normal and edge conditions.
- **U — Unverified:** needed behavior has not been checked; do not silently treat it as a pass. **N/A** requires a reason tied to scope.

Do not average away a blocker with polished visuals. Block readiness on a broken main path, concealed material consequence, inaccessible essential interaction, silent loss, or false success. As a local review target, relevant dimensions should reach 2 with no unresolved blockers; unverified critical behavior remains a stated limitation. A screenshot cannot establish interaction or recovery scores. Improving from 2 to 3 takes evidence, not another decorative pass.

When reporting a review, lead with the most consequential concrete defect, its affected story/state, and the smallest shared fix. Include enough evidence to reproduce it. Report strengths and uncertainty accurately; do not pad the review with aesthetic preferences presented as objective defects.

## Worked application: team members

Assume the product supports invitation, editable roles, revocation, and a shared members table. Confirm its actual permissions and mutation guarantees before implementing.

- **Main surface:** “Team members,” searchable member rows with meaningful role/status, and a visible “Invite member” action for authorized users. Omit a subtitle that merely repeats the title.
- **Contextual depth:** each row has identifiable actions; an occasional resend or revoke command belongs there. Show the selected person and consequence before a consequential revoke.
- **Invite flow:** labeled email and role, with a short explanation only for a non-obvious permission difference. Keep the selected role and its material scope visible before sending. Optional advanced settings may be disclosed separately.
- **Pending/error:** prevent harmful duplicate sends, preserve entered values, distinguish malformed address from an existing member or service failure, and reflect an uncertain server result honestly.
- **Completion:** update the appropriate row/state after a verified result. Distinguish an invitation request accepted by the service from a recipient accepting it. Avoid implying delivery or membership before it is established.
- **Edge checks:** viewer access, permission revoked while open, long names, keyboard use, narrow layout, empty collection, no search matches, cancellation, and supported retry behavior.

The result can look quiet because the behavior has been worked through. Its depth remains available when the task requires it.
