# Overlays and feedback

Use [official component links](component-index.md) and the installed base's interaction contract. Choose the least interruptive surface that supports the task. Any overlay must remain usable with keyboard, touch, zoom, and long content.

## Dialog

A modal task that temporarily makes background content inert. Use trigger, content, header/title, optional description, task content, and relevant footer/actions/close control. Supply an accessible title even if visually hidden. Use a description only when it helps; wire or omit description association correctly. Preserve focus containment, initial focus, Escape/dismissal rules, and return focus to the invoking control or a logical successor. Prefer a page for long, deep-linkable work. Do not nest interactive triggers or stack dialogs to compensate for unclear navigation.

## Alert Dialog

Interrupts for a consequential decision that needs a response. Compose title, concise consequence, explicit cancel, and a named action. For irreversible deletion, emphasize the destructive action and consider initial focus on the least destructive choice according to the primitive's pattern. Confirmation text must state the actual object and consequence. Do not use it for every harmless action. Async confirmation must retain a recovery path on failure; ensure automatic close behavior does not hide a failed operation.

## Sheet

An edge panel for supporting work such as filters, quick detail, or a short edit. It inherits dialog responsibilities: title, focus, dismissal, and accessible actions. Use the project's shared panel width and layout; keep controls reachable when content scrolls. Preserve the background context without implying it remains interactive when modal. For substantial editing, navigation history, or deep linking, a full page may be more appropriate. Avoid recreating each page's Sheet padding and footer.

## Drawer

A sliding panel, often useful for touch/mobile tasks. Use its documented root/trigger/content/header/title/footer/close composition and supported direction/snap behavior. Provide visible dismissal and actions in addition to dragging. Responsive Dialog/Drawer patterns should reuse the same task body and form state, not maintain two independent forms. Account for the on-screen keyboard, scroll, and focus. Do not infer that every drawer is necessarily bottom-only or nonmodal.

## Popover

An anchored surface for compact contextual content or interaction, such as a filter or date picker. Use trigger/content and supported header/title/description parts when available. Keep content small enough to remain anchored and comprehensible on narrow screens. Use Dialog/Sheet for a sustained task and Tooltip for a short noninteractive hint. Preserve dismissal and focus return; inspect modal/nonmodal options instead of assuming a Popover creates the same focus trap as a Dialog.

## Tooltip

A short supplemental hint shown on hover and keyboard focus. Use provider/trigger/content as documented. Name the trigger independently; a tooltip is not a dependable substitute for an accessible name or visible essential instructions. Keep content noninteractive. If it contains links or controls, use a suitable Popover. Ensure dismissal and hover/focus persistence meet accessibility needs. Omit redundant tooltips that repeat an already clear visible label unless they convey a useful shortcut or additional meaning.

## Hover Card

A preview of content behind a link, such as a profile preview. The linked destination must provide the information independently. Treat the card as optional enhancement; never place the only explanation, error, or required action there. If keyboard/touch users need the content to complete the task, expose a persistent or explicitly triggered surface instead. Do not confuse a rich preview with a Tooltip or command menu.

## Alert

A persistent contextual callout. Compose Alert, title, description only if useful, and supported action slot when needed. Place it near the affected region; use destructive styling for an actual error, not routine information. Keep urgent announcements distinct from static advisory content: inspect the default role before rendering many alerts or changing live-region behavior. Use a neutral inline note for ordinary help that does not require callout weight. Avoid multiple banners competing for attention.

## Toast

Temporary feedback for a completed or progressing event when the visible UI does not already communicate enough. Current Base UI uses its toast wrapper and manager (`toast.add`); the old Radix/Aria toast component is deprecated in favor of Sonner. Verify the project's installed system rather than adding a second one. A toast must not be the sole location for critical failures, required input, or an essential action. Announce appropriately, avoid duplicates, and make Undo available only when it actually reverses the action.

## Sonner

The current toast solution for Radix and React Aria projects. Mount one Toaster at the appropriate app boundary and call the installed `toast` API. Use promise/loading-to-result feedback for real asynchronous work when helpful. Preserve actionable errors somewhere persistent when users may miss the toast. Avoid automatically adding both a toast and a new banner for every success. Do not replace a working Base UI toast system merely because Sonner is familiar.

## Empty

Represents an honest absence of content using header/title, optional media/description, and a useful action/content region. Distinguish a first-use empty collection, no search matches, cleared/finished work, insufficient access, and failure to load. “No records yet” is wrong for a failed request. Match the action to the cause: create, clear filters, retry, or request access only when supported. Use the space for orientation and recovery, not promotional filler. A title and action can be sufficient without extra copy or artwork.

## Progress

Communicates measurable completion. Provide a name, real current value and bounds, and relevant units or stage. Use a supported indeterminate state when total work is unknown; do not fabricate percentages. A text count such as “8 of 12 files” can carry more meaning than a generic description. Throttle announcements so assistive technology is not overwhelmed. Progress is not confirmation that a remote save or upload has completed.

## Spinner

Indicates work whose duration/proportion is unknown. Use in the affected button or region with an accessible status, preserving context and layout. Hide the visual spinner from assistive technology when adjacent text already announces the state. Keep interaction disabled only where duplicate actions would be harmful. Do not leave a spinner indefinitely without an error/retry path, or animate purely decorative UI to imply activity.

## Skeleton

Reserves the shape of content while it loads. Use the shared component and a structure close to the eventual layout; keep placeholders presentational and announce loading once at the containing region if necessary. Preserve stable controls and existing data during background refresh when appropriate. Do not show fake readable values, or leave skeletons in place after a known error or empty result. Respect reduced-motion preferences and avoid unnecessary layout shifts.
