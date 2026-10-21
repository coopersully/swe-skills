# Forms and selection

Use this guide to choose the control and its composition. Fetch the component's base-specific documentation through the [index](component-index.md) before coding; verify installed exports and state props. The choices below are design guidance, not a replacement for the actual API.

## Field

Owns the relationship between label, control, help, and error. Compose `FieldGroup` → `Field` → `FieldLabel` + control + optional `FieldDescription`/`FieldError`. Use `FieldSet`/`FieldLegend` for a related question or control group; `FieldContent` supports side-by-side label/control arrangements. Prefer documented horizontal/responsive orientation for settings rows. Set the field's invalid/disabled styling and the control's real state separately. Explicitly associate labels and description/error IDs; a wrapping group does not automatically label every input. Do not add helper text merely because the slot exists.

## Label

Names a control; it is not a small heading or placeholder. Prefer `FieldLabel` inside Field and the standalone `Label` for appropriate standalone controls. Connect `htmlFor` to the focusable input's ID or use the primitive's supported labeling mechanism. Clicking the label should focus or toggle the intended control. Keep necessary units or optionality visible. A visually hidden label is suitable only when the surrounding UI already makes the purpose clear to sighted users.

## Input

Collects one line of data. Choose appropriate `type`, `inputMode`, `autoComplete`, and constraints; preserve native keyboard and password-manager behavior. Use a label, keep user input after errors, and explain only non-obvious constraints. Use `Input type="file"` or an existing upload block for upload entry; Attachment displays file state. Numbers such as postal codes or account identifiers may need text input, not a numeric spinner. Do not use placeholder-only labeling or arbitrary fixed widths for every field.

## Textarea

Collects multiple lines of user-authored text. Compose with Field, a useful starting height, and the project's resize behavior. Add a limit/count only when a real constraint exists; describe the remaining capacity accessibly without announcing every keystroke. Avoid clipping long entries, disabling useful resizing, or intercepting Enter for submission in ordinary multiline forms. A message composer may use an explicit documented keyboard convention with a visible Send action.

## Input Group

Combines a text control with units, icons, shortcuts, or related actions. Use `InputGroupInput`/`InputGroupTextarea` and `InputGroupAddon`, with `InputGroupButton` where appropriate. Use documented inline/block alignment, not absolutely positioned buttons over an Input. The control still needs its own accessible label. Hide decorative search/currency icons from assistive technology; name clear, reveal-password, copy, and submit actions. A persistent unit can replace repetitive hint copy when its meaning is clear and programmatically conveyed.

## Input OTP

Handles verification codes with `InputOTP`, groups, slots, and optional separators. Configure actual code length and character pattern; preserve paste and one-time-code autofill. Name the entire code input and describe expiry/resend rules only if known. Wire resend, pending, failure, and success to real behavior. Avoid separate uncontrolled single-character inputs, disabled paste, or an invented countdown. Retain access to another supported authentication method when available.

## Checkbox

Captures independent yes/no answers or multiple selections to submit. A group needs FieldSet/Legend plus an associated label for each control. Use indeterminate state for a genuine partially selected aggregate, such as table selection, and define whether “Select all” means visible rows or all results. Do not treat `indeterminate` as a truthy checked boolean in handlers. Do not preselect consent or use a Checkbox as an immediate settings switch without an established reason.

## Radio Group

Captures exactly one answer from a visible set. Use `RadioGroup`/`RadioGroupItem` within a named FieldSet, with clear labels and any genuinely distinguishing descriptions. Preserve arrow-key navigation and a single group name/state. Use for plan, delivery, or preference choices when users benefit from comparing them. Do not substitute a row of independently pressed Buttons. A default is appropriate only when the task has a valid, honest default; required choices need not be preanswered.

## Switch

Represents an on/off setting, especially an immediate change. Use a stable setting label and place any consequence or scope directly beside it. If the screen uses explicit Save, follow that established model and make unsaved state understandable. Reflect the real persisted/pending/error result; roll back or show recovery on failure. Do not change the label from the setting name to a different action after toggling, or use a Switch for consent, navigation, or submitting a one-time command.

## Select

Chooses from predefined values when a compact closed control fits. Compose root, trigger/value, content, groups, and items according to the base. Use clear option labels and a meaningful unselected state. Do not assume multiple selection or object values are supported across bases. Use RadioGroup when comparing a few answers matters, Combobox when finding among many options matters, and DropdownMenu for commands. Preserve keyboard/typeahead behavior and announce errors on the proper control.

## Native Select

A styled native select for straightforward option picking with browser/mobile behavior and less custom interaction. Compose `NativeSelect`, options, and optgroups when useful; label it as any input. Prefer it when rich option rendering or search offers no material benefit. Do not add a custom dropdown solely for visual novelty. Check actual submitted value and disabled/required behavior, including a placeholder option that must not accidentally become a valid answer.

## Combobox

Supports finding and choosing from suggestions. Current parts include root, input, content, list, items, empty state, and optional chips/groups; exact composition varies by base and project age. Distinguish the search text from the committed value. Define whether free text is accepted, whether choices are single/multiple, and what clear means. Give async results truthful loading/no-match/error states; avoid clearing a valid selection on a transient request failure. Keep keyboard selection, readable item names, chip removal, and disabled choices accessible. Do not reuse it as a command palette when the task is executing commands.

## Slider

Selects an approximate value or range along a continuum. Use named bounds/thumbs, units, current value, and appropriate min/max/step. For precise numbers, provide a synchronized numeric input or choose Input instead. Preserve keyboard increments and a non-drag means of setting values. Single-thumb value shapes differ across bases. A visual number near the track is not automatically an accessible thumb name/value description. Do not use a range slider for arbitrary categories without meaningful order.

## Calendar

Presents dates spatially for single, multiple, or range selection as supported by the installed calendar. Use its documented navigation, locale, disabled dates, and selection modes. Keep month/year changes and keyboard focus predictable. Define the timezone and distinguish date-only data from instants before formatting or serializing. A scheduling calendar differs from asking for a memorized date of birth; a typed date or month/year selection can reduce navigation effort. Explain unavailable dates if the reason affects the task.

## Date Picker

The official recipe composes Popover and Calendar; do not invent a `DatePicker` import unless the project exports one. Reuse an existing shared date-picker block. Include a meaningful label, selected date/range, clear behavior if optional, and discoverable format constraints for text entry. Respect locale/timezone and range validation. Do not require months of arrow clicking for a known historical date or discard a partially entered range when the popup closes. Match overlay focus and mobile behavior to the actual implementation.

## Questionnaire

Builds a sequential question flow with `Questionnaire`, progress, items, titles, choices/input, errors, and navigation actions. Use when stepwise answers help the task; use a regular form for quickly editable settings. Fixed choices retain radio/checkbox semantics, and input needs a label. The primitive owns ordered items, answer state, validation, progress, and navigation; the host owns persistence, transport, branching, and cancellation. Preserve back navigation and entered answers. Distinguish optional Skip from Next and actual Submit; do not auto-submit when a choice is merely selected. Verify resume and conditional-step behavior before promising it.

## Shared form behavior

Reuse the project's form library and validation schema. Use explicit button types; secondary actions inside a form must not submit accidentally. Validate at a useful time without shouting errors before the user has a chance to answer. On submission failure, preserve input, associate specific errors, and focus the error summary or first invalid field according to the established pattern. Global service failures belong in a persistent form-level message with a real next step.

For longer or consequential flows, provide a review step when correction would be costly. Do not invent backend persistence, permissions, default answers, or successful outcomes to finish the appearance. See [copy](ux-copywriting.md) and [accessibility](accessibility.md).
