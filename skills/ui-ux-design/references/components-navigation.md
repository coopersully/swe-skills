# Actions and navigation

Component documentation links are in the [index](component-index.md). Choose by behavior before visual similarity; read [action hierarchy](themes-and-actions.md) for variants.

## Button

Triggers an action. Use built-in variant and size, and explicit submit/button behavior in forms. For navigation, retain a real link even if it looks like a Button; use the base's documented composition. Use a concrete label, stable dimensions while pending, and supported disabled/busy behavior. Compose Spinner where needed rather than inventing unsupported props. Reserve icon-only buttons for clear contextual actions with an accessible name. Primary visual emphasis describes priority; it does not make every clickable element primary.

## Button Group

Visually groups related commands, such as a main action plus its split-menu trigger. Compose ButtonGroup with Buttons and documented separator/text slots; give the group a meaningful name when needed. Individual commands remain separate keyboard targets. Keep sizes consistent. Use ToggleGroup for persistent pressed selections. Do not group unrelated actions simply to fill a toolbar, and do not label a menu-only trigger with the main action's name.

## Toggle

A two-state pressed command, such as formatting or a persistent view option. Use the primitive's pressed state and an accessible name that identifies the operation; show state beyond color. Keep its meaning stable when selected. It is not a form checkbox, a settings Switch, or a route link. Icon-only formatting can work in a familiar toolbar with accessible naming and supplemental tooltip.

## Toggle Group

A related set of pressed-state controls with single or multiple selection. Useful for formatting tools or compact view/filter options; use real grouping, label, and supported state props. Check whether the current selection can be cleared; prevent an empty state only if the product requires one selected option. The count of options alone is not the deciding factor. A submitted answer belongs in RadioGroup/Checkbox, and selecting a panel belongs in Tabs.

## Tabs

Switches between related panels in one context. Compose `TabsList`/`TabsTrigger` and corresponding `TabsContent` with stable values and meaningful short labels. Preserve keyboard and selected-panel semantics. Use manual activation if loading a panel would make arrow-key navigation slow. Do not disguise a multi-step required form or unrelated page destinations as tabs. If tabs are route-backed in the project, retain its routing, deep-link, history, and accessible behavior. Avoid clipping a long tab list without discoverable access to hidden tabs.

## Sidebar

Provides an application's persistent navigation shell. Start from the shared app sidebar or a matching official sidebar block. Use SidebarProvider, Sidebar, header/content/groups/menu/footer, the documented trigger, and SidebarInset when appropriate to the variant. Keep active state, collapsed tooltips, mobile Sheet behavior, and width tokens consistent. Use real route links with current-page semantics. Do not implement a second mobile menu that diverges from desktop navigation. Check built-in keyboard shortcuts for collisions with the product.

## Navigation Menu

A hierarchy of site links, often with grouped navigation panels. Compose list, items, triggers, content, and links with the actual router integration. Keep destination names concrete and preserve link semantics. Use it for website navigation; use DropdownMenu/Menubar for command surfaces. Rich panels should remain keyboard reachable and usable without hover. This component is not present in every base's current catalog; verify availability rather than importing a different library to imitate it.

## Breadcrumb

Shows location in a meaningful hierarchy, not a history of visited screens. Compose list/items with links to ancestors and a current-page element. Omit it for a flat hierarchy that users already understand. Collapse long trails using the documented overflow pattern with accessible hidden destinations. Separators are decorative; current-page text should not misleadingly behave like a new destination. Use real record names without allowing long names to erase important context.

## Pagination

Navigates a bounded collection. Compose content/items, page links, next/previous, and optional ellipsis. Expose current page and unavailable controls correctly; a disabled-looking anchor must not still navigate. Define page size, result total, and filter interactions using real data. Preserve query state and selected rows according to the product contract. For server-backed tables, do not paginate only the fetched subset while claiming it represents the full result set. A useful range label can replace an explanatory paragraph.

## Command

A searchable command or destination palette, commonly in a documented CommandDialog composition. Use input, list, groups, items, and empty state; name the dialog and search input. Include contextual command names and real supported shortcuts. Separate display labels from stable command IDs and search keywords. Execute only on activation, not highlight. Preserve focus return and Escape behavior. Do not use a command palette as the only way to reach essential features.

## Dropdown Menu

Offers contextual commands from an explicit trigger. Use content/groups/items/labels/separators and supported checkbox/radio/submenu parts when the menu itself changes state. Use short action labels, group related commands, and visually separate destructive actions. Keep a frequent primary action visible outside overflow. The trigger needs an accessible name, especially in rows: “Actions for Willow House” identifies the target. Use Select for choosing a field value and Popover for rich interactive content rather than placing a form inside menu items.

## Context Menu

Offers commands through a contextual right-click or equivalent interaction. Compose trigger/content/items and preserve the primitive's keyboard invocation. Treat it as a convenience layer; expose the same essential commands through a visible control, especially on touch devices. Keep actions consistent with the corresponding DropdownMenu. Do not hide destructive consequences or the only route to editing behind an undiscoverable gesture.

## Menubar

A persistent desktop-style command strip, such as an editor's File/Edit/View. Compose menus, triggers, content, groups, and items, preserving its arrow-key model. Use only when the product warrants an application command system; ordinary site navigation should remain links. Show shortcuts only when implemented. Verify base availability and narrow-screen strategy; do not ship a nonfunctional desktop metaphor merely because it looks sophisticated.

## Kbd

Displays keyboard keys or key combinations with `Kbd`/`KbdGroup`; it does not register shortcuts. Render only commands the application actually supports, using platform-appropriate naming where known. Treat it as supplemental discovery, never the only instruction. Keep the action understandable without its shortcut and avoid globally capturing single letters while someone types. Do not show decorative Command-K badges on controls with no shortcut handler.
