# Accessibility and focused verification

Target WCAG 2.2 AA. This guide selects common checks for shadcn screens; it is not the full standard or an automatic conformance certificate. Use the actual primitive's documentation and [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/patterns/) for the interaction being changed.

## Semantic structure and names

Use real links for navigation, buttons for actions, labels for controls, fieldsets/legends for related answers, and table semantics for row/column data. Preserve logical heading and DOM order. Use a page landmark and clear section naming; do not add ARIA roles that conflict with native elements.

Icon-only controls need accessible action names. The accessible name should contain the visible label when one exists. Give repeated row actions enough object context to distinguish them. Provide image alternatives according to purpose; hide decorative imagery/icons that repeat adjacent text. A placeholder, tooltip, or nearby heading does not automatically name an input. [Label in Name](https://www.w3.org/WAI/WCAG22/Understanding/label-in-name.html), [Name, Role, Value](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html)

## Keyboard, focus, and overlays

Exercise the task using Tab/Shift-Tab and the component's supported Enter/Space/arrow/Home/End/Escape behavior. Keep one sensible focus model per widget. Verify overlays have accessible titles, appropriate initial focus, modal containment where applicable, dismissal, and focus return. If an action removes its trigger, move focus to a logical successor. Do not create nested buttons or put unrelated links inside menu items/tooltip content.

Keep a visible focus indicator and ensure sticky regions/overlays do not fully obscure the focused component (AA minimum). Prefer keeping it fully visible. Do not incorrectly call the stricter WCAG focus-appearance size criterion an AA requirement. [Focus Visible](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html), [Focus Not Obscured (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html)

## Contrast and non-color meaning

Measure the actual foreground/background pair, including muted text and changed hover, selected, error, and dark states. Normal text needs at least 4.5:1; large text needs 3:1 (roughly 24 CSS px regular or 18.7 CSS px bold). Applicable exceptions exist; do not generalize inactive-control exceptions to active help text. [Contrast Minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

Visual information needed to identify an active control/state and meaningful graphics generally needs 3:1 against adjacent colors, subject to the criterion's exceptions. Not every decorative border needs contrast testing. Text labels, icons, patterns, or other cues must carry meaning alongside color. [Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html), [Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)

Do not assume primary/foreground combinations, reduced opacity, or a raw brand palette pass because an upstream screenshot looks good. Check real rendered states. Charts need readable labels, meaningful structure, and an accessible summary/data alternative in addition to a palette.

## Reflow, targets, and motion

Test narrow layouts around 320 CSS px and zoom. Avoid two-dimensional page scrolling except for content that genuinely requires it, such as a data table; keep such overflow within a usable region. Check long names, translated labels, enlarged text, and on-screen keyboards. [Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)

WCAG 2.2 AA target size is at least 24 × 24 CSS px or an applicable spacing/equivalent/inline/other exception. Prefer larger, comfortably spaced targets—often 44 × 44 for touch—without mislabeling 44 px as the universal AA minimum. An icon's painted size and its target size are different. [Target Size Minimum](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)

Provide a single-pointer alternative to drag-only functionality where required; keyboard support alone does not satisfy that pointer requirement. Support motion preferences, avoid unnecessary autoplay, and provide required pause/stop mechanisms for moving content. [Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html), [Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)

Hover/focus content must be appropriately dismissible, hoverable, and persistent under the criterion's conditions. Required instructions and critical errors cannot live only in a Tooltip or HoverCard. [Content on Hover or Focus](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus.html)

## Forms and feedback

Associate label/control IDs and description/error IDs. Use the correct primitive invalid/disabled props in addition to style attributes. Required and optional state must be understandable. Keep specific validation errors near the relevant control, preserve entered values, and manage focus after failed submission. Do not announce an error repeatedly on every keystroke. [Error Identification](https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html), [Labels or Instructions](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)

Use live regions according to urgency: routine progress/success usually needs polite status, while urgent errors may warrant alert behavior. Avoid duplicate announcements and do not move focus to a toast. Keep critical error recovery persistent. Streamed chat should not speak every token. [Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)

Allow paste, password managers, and suitable autocomplete. Avoid unnecessary re-entry and authentication steps that impose unsupported cognitive tests; preserve available alternatives. [Accessible Authentication Minimum](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html), [Redundant Entry](https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry.html)

## Verify proportionally

1. Inspect the rendered changed screen/block, including relevant loading/empty/error/pending states, narrow and wide layout, and supported light/dark themes.
2. Complete the principal task with keyboard. Check names/roles/state in the accessibility tree and screen-reader behavior where practical, especially changed dialogs, fields, menus, and live updates.
3. Run the project's existing focused lint/type/build checks. Use available automated accessibility checks to find structural issues; inspect actual contrast and interaction separately.
4. If a shared variant/token/primitive changed, inspect representative consumers that exercise different surfaces and states. Add focused behavior tests only when they protect meaningful behavior; do not create tests that merely assert classes or copy wording.
5. Report actual checks and limitations. If the app could not run or no screen reader was used, say so when relevant. Automated passes and semantic source review do not prove full WCAG conformance.
