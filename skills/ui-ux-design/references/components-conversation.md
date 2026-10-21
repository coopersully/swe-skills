# Conversation components

Use these documented primitives for chat and messaging where available. See the [component index](component-index.md) and bundled [chat rules](../vendor/shadcn/rules/chat.md). Verify installed availability before importing newer components into an older project.

## Message

Structures a conversation row with optional avatar/header/footer and aligned content. Compose MessageAvatar, MessageContent, Bubble, and optional metadata; use MessageGroup for consecutive messages when appropriate. Keep sender identity and meaningful time/status understandable without relying on left/right alignment alone. Label copy, retry, reaction, and other icon actions with their actual purpose. Do not repeat sender names and timestamps on every line if grouping already communicates them clearly.

## Bubble

Provides the message surface, grouping, alignment, and reaction composition. Use BubbleContent and supported variants; let shared components own corners and colors. Alignment and color may reinforce the sender but must not be the only distinction. Reactions need a clear accessible summary when presentational, or individually labeled buttons when interactive. Avoid nested buttons/links when making a bubble interactive. A long-message “Show more” control must preserve access to the full content and expose expansion state.

## Attachment

Shows a file/image with media, title, description, actions, and real upload state. Compose AttachmentMedia/Content/Title, optional metadata, Actions/Action, and supported Trigger; group attachments with AttachmentGroup. Wire idle/uploading/processing/error/done to real state and name retry/remove/download actions. Present file type/size or failure detail when it informs a decision. Whole-item triggers and independent actions must not become nested controls. Keyboard users must reach overflow content; a presentational scrolling group may need an explicit focusable, labeled region. This component does not implement file transport or permissions.

## Marker

Represents a compact system note, status line, or labeled conversation divider. Use MarkerIcon/Content and the relevant default/separator/border variant. A newly changing progress note may use `role="status"`; a date divider is ordinary text with decorative rules. Do not add `role="separator"` to meaningful divider text, because its contents may become presentational. Prefer specific states such as “Uploading 2 files” to generic “Working.” Omit routine system chatter that does not help the user understand progress or outcomes.

## Message Scroller

Owns transcript anchoring, live-edge following, previous-history insertion, restoration, and jump-to-latest. Compose Provider → Scroller → Viewport → Content → Items, with stable message IDs and the documented scroll button inside the frame. Use built-in scrolling and hooks rather than new ResizeObserver/scrollTop logic. Let users reading earlier messages stay there when new content arrives. Retain the labeled keyboard-scrollable viewport and log semantics; consider `aria-busy` while streaming to avoid token-by-token announcements. Do not add redundant live regions around every message. Verify behavior with history, long streaming messages, and keyboard scrolling; the component is not automatically a virtualization system.

## Screen composition

Use a shared conversation header, transcript block, and composer block. Build the composer from appropriate Field/InputGroup parts with a Send action and supported attachment controls. Preserve draft text after a failed send. Distinguish sending, sent, failed, generating, and canceled states using real application events. Show Stop only when cancellation works; show Retry only when retries are supported and their effect is understood. Message content is data: render it with the project's established safe renderer rather than injecting raw HTML.
