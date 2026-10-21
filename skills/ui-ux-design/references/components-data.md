# Layout, display, and data

Use the [index](component-index.md) for component documentation. These building blocks organize meaning; they are not a requirement to put every piece of content in a decorated container.

## Card

Groups a coherent unit of content with a distinct surface. Use CardHeader/Title, optional Description/Action, CardContent, and Footer when actions or supporting content warrant one. Omit unused slots. Use existing size and spacing APIs; centralize repeated adjustments in a shared block or variant. Prefer an unboxed section when a border adds no meaningful grouping. Avoid nested cards, heading duplication, and making an entire card a button when it contains other interactive controls.

## Item

A compact row or tile with media, title, optional description, and actions. Use ItemGroup/Separator and ItemMedia/Content/Actions as appropriate for lists, people, or resources. Use Field for data entry and Attachment for a file with upload state. Interactive rows need a real link/button using supported composition; keep independent row actions out of nested interactive elements. Do not fill every row with icons and descriptions when a clear name plus status is sufficient.

## Table

Presents values whose row/column relationships matter. Use actual Table/Header/Body/Row/Head/Cell parts and a caption or accessible name. Keep headers associated with data; align numeric values consistently and format units/dates in shared formatters. Put row commands in a consistent action cell. Make overflow reachable without hiding essential identifiers. Use a simple Table for static data rather than introducing a full table engine; use Item/list patterns when comparison across columns is not the task.

## Data Table

A shadcn Table composed with TanStack behavior; it is a recipe, not a universal primitive. Reuse the project's DataTable, column header, toolbar, visibility, pagination, and selection components. Define stable row IDs, sorting/filter semantics, server versus client ownership, selection scope, and loading/empty/error states. Current upstream docs may use a newer major than the project. Do not copy incompatible table APIs, sort only one fetched page while claiming global order, or silently lose selections. Prefer focused row actions and a visible selected-count/bulk-action region over repeated primary buttons.

## Chart

Uses shadcn's ChartContainer/config, tooltip, and legend composition with Recharts. Choose the chart for the analytical question: line for change over time, bars for category comparison, a simple table when precise lookup matters. Use stable series labels, units, and chart theme tokens. Provide a measurable container, truthful scales, keyboard support through the supported accessibility options, and a text summary or accessible data alternative. Do not rely on hue or hover-only tooltips to convey the conclusion; do not assume a chart library makes the complete visualization accessible.

## Badge

Compact metadata, count, category, or status. Use existing variants and a shared domain-status mapping. Include the actual state as text; color alone is insufficient. An ordinary Badge is informational, not an action, selection control, or substitute for a heading. If it is a link or dismissible selection, use the correct documented composition and accessible target/name. Avoid giving every metadata value a pill: plain text is often easier to scan.

## Avatar

Represents a person or entity with image and fallback. Always supply AvatarFallback and use a consistent initials/icon fallback. Use a useful image alternative when identity is not otherwise conveyed, and avoid duplicate announcements next to an already visible name. Current size/group/badge helpers should be preferred over ad hoc overlapping circles. An avatar used as a menu trigger must have an action name; initials alone do not tell users that an account menu will open.

## Accordion

Presents a set of titled disclosure sections. Compose root, item, trigger, and content; select single/multiple expansion using the actual base API. Use for secondary detail, FAQ, or sections people can choose to inspect. Keep critical instructions, errors, and the primary action visible rather than hiding them to make a screen look shorter. Preserve heading hierarchy and trigger keyboard behavior. Do not add nested buttons inside the trigger or make every form section collapsible by default.

## Collapsible

Shows or hides one related region. Use a real trigger with the primitive's expanded/controls relationship and clear open/close meaning. Appropriate for optional advanced settings or extra detail; use Accordion for a collection of named sections. Preserve relevant input state while collapsed and expose hidden validation errors when necessary. Do not collapse information users must read before acting merely to remove visible copy.

## Separator

Separates genuinely distinct groups visually or semantically. Use the existing component and appropriate orientation/decorative setting rather than styled border divs. Avoid redundant separators when spacing or headings already communicate the groups. For text-bearing conversation dividers, use Marker; adding separator semantics to a meaningful text label can hide that text from assistive technology. Keep separators out of tab order unless the element is actually an interactive resize control.

## Scroll Area

Styles a bounded scrolling region while retaining native scrolling behavior. Use for a genuinely bounded panel or list; ordinary page scrolling often needs no special wrapper. Supply appropriate dimensions, horizontal scrollbar where needed, and keyboard reachability/name if the region otherwise cannot be operated. Avoid nested scroll traps or hiding all scroll affordances. It does not add virtualization. For conversation anchoring/streaming/history, use MessageScroller instead of hand-building those behaviors here.

## Resizable

Provides adjustable split panels using panel group/panels/handles. Use for workspaces where changing proportions benefits the user. Define sensible minimum sizes and preserve supported keyboard resizing; also provide a non-drag pointer alternative where required. Check the installed library version's orientation/direction and sizing APIs. Reflow to an appropriate narrow-screen layout rather than squeezing both panes beyond usability. A custom border pretending to be a handle loses the provided interaction behavior.

## Aspect Ratio

Reserves a stable proportional media area, reducing layout jumps. Use a meaningful ratio, responsive width, and an intentional fit/crop strategy. The wrapper does not replace image alt text or intrinsic sizing requirements. Do not crop essential document, chart, or instructional content to achieve a decorative ratio. Favor the same ratio within a collection so repeated media blocks align without per-item dimensions.

## Carousel

Shows a horizontally or vertically navigable series using Embla-based content/items and controls. Use only when sequential browsing is helpful; important content should not be hidden by default. Provide named next/previous controls and keyboard operation, indicate position where useful, and keep focus predictable. Prefer no autoplay; if enabled for a real reason, provide pause/stop and respect reduced motion. A simple grid or list is often better for comparison or task completion.

## Direction

Provides text-direction context to supported primitives. Set language and document direction appropriately and use the matching DirectionProvider when required. Prefer logical start/end layout and the project's RTL setup over scattered left/right fixes. Verify menus, sheets, breadcrumbs, icons, and keyboard behavior in the intended direction. Do not mirror every icon automatically: directional navigation may change while logos and nondirectional symbols do not.

## Typography

The documentation provides typography styles, not a guaranteed installable Typography root. Use semantic headings, paragraphs, lists, quotes, and code through the project's shared text/section components or established utility recipes. Preserve the theme's scale and readable line lengths. Heading levels describe hierarchy, not desired font size. Do not scatter ad hoc font sizes across pages, turn every short description into muted tiny text, or add explanatory paragraphs just to match a demo's visual density.
