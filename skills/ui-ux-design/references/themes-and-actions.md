# Themes, colors, icons, and action hierarchy

This is the skill's shared styling policy, informed by [shadcn theming](https://ui.shadcn.com/docs/theming), [Button](https://ui.shadcn.com/docs/components/radix/button), and [Carbon's action hierarchy guidance](https://carbondesignsystem.com/components/button/usage/). Carbon informs the hierarchy; shadcn supplies the implementation and variant names. Do not import another design system's visual rules.

## Keep the existing theme coherent

Inspect theme CSS, `components.json`, the installed component variants, and shared screen styles. Preserve the current shadcn preset/style and brand decisions. Theme coherence does not mean every project looks identical: each project keeps its own token values and visual identity.

Choose existing variants first, then a shared component/block variant for a repeated need, then a theme-token change when the meaning is system-wide. A token change has broad effects; inspect representative consumers. A one-screen layout constraint is not a reason to change all Cards or Buttons.

Use Tailwind layout utilities at the screen boundary. Keep component colors, typography, radius, and repeated density treatment in their shared owner. Avoid styling through brittle descendant selectors or overriding internal data-slot selectors to work around a missing public variant. A documented hook such as `--card-spacing` may be appropriate inside a shared Card-based block. Avoid spreading custom values across consumers.

## Color is a semantic contract

Use the theme's surface/foreground pairs and inspect actual contrast. Preserve roles for page, card, popover, primary, secondary, muted, accent, destructive, focus, and sidebar tokens. `accent` is an interaction treatment, not an instruction to add a bright brand accent everywhere. Muted text still needs to be readable. Chart colors identify series, not general application status.

Local product decisions:

| Meaning | Treatment | Avoid |
| --- | --- | --- |
| Main action | Existing primary/default Button treatment | A custom brand background at each call site |
| Supporting action | Consistent outline or secondary variant | Several equal-weight primary actions in one task region |
| Hover/focus/selection | Supported component state styles and theme tokens | Hand-built selected states that remove keyboard semantics |
| Error/destruction | Existing destructive variant/token plus explicit text | Red for every canceled, overdue, negative, or inactive value |
| Success/warning/info | Existing domain-status mapping; add shared semantic tokens only for a real repeated need | Assuming these tokens or variants already ship everywhere |
| Neutral state/metadata | Plain text or restrained existing Badge variant | Brand-colored pills for every value |
| Data series | Chart configuration with stable labels/colors | A random series color reused as a status code |

Map a brand color to a semantic role only if it works for that role in all relevant states. A logo's brand color can remain an asset color; it need not become text, focus, success, or the page background. A monetary decrease may be good, bad, or neutral depending on the metric. Do not encode business meaning from the sign alone.

Status palettes need text labels and, where useful, distinguishable icons or shapes. Centralize status-to-label/icon/variant mapping in the domain layer. For a new shared status role, define light and dark values and their foreground pairing, register them with the project's Tailwind version, and check contrast on real surfaces. Do not invent actual color values merely to imitate a demo.

## Tailwind version and color-format compatibility

Use the existing global CSS and theme configuration. A full-color variable and a channel-only variable require different mappings:

```css
/* If the project stores complete color values, such as oklch(...): */
@theme inline {
  --color-warning: var(--warning);
  --color-warning-foreground: var(--warning-foreground);
}
```

```js
// Tailwind v3: complete CSS color value stored in the variable.
colors: {
  warning: "var(--warning)",
  "warning-foreground": "var(--warning-foreground)",
}

// Alternative v3 convention: HSL channels, not a full hsl(...) value.
// Use only when the CSS variable actually stores HSL channels.
colors: {
  warning: "hsl(var(--warning) / <alpha-value>)",
}
```

These are mapping examples, not instructions to add warning colors to every project. Never combine a full `oklch(...)` variable with another wrapping `oklch(...)` call. Preserve the project's opacity convention and verify the generated CSS. Do not replace an older radius formula, color representation, or dark-mode provider simply because upstream now uses a different one.

## Button variants

These names describe the common current shadcn variants; verify installed availability. `primary` and `tertiary` are hierarchy concepts, not guaranteed Button props.

| Variant | Use | Typical example |
| --- | --- | --- |
| `default` | Main action for the active task/decision region | Create project, Save changes |
| `outline` | Supporting action that benefits from a clear boundary | Cancel, Export, Filters |
| `secondary` | A supporting filled action in the project's established hierarchy | Preview, Duplicate |
| `ghost` | Low-emphasis contextual or toolbar action | Row actions, compact utility controls |
| `destructive` | A genuinely destructive command or final destructive confirmation | Delete workspace |
| `link` | Text-like treatment; preserve link versus button semantics | A real destination or low-emphasis textual action |

Prefer one dominant action per active task region. A modal can have its own dominant action even if the underlying page has one; a repeated list does not need a primary Button in every row. Match supporting variants consistently with the project. Do not make Cancel destructive. Separate dangerous actions from the normal form-submit area when they have a different consequence.

Use supported sizes instead of repeated height/padding patches. Icons in current components use `data-icon="inline-start"` or `"inline-end"`; let the component own sizing where its styles do so. Use the configured icon family. Do not add Lucide to a project already using another consistent library merely for convenience.

## Text, icon, or both

| Context | Default |
| --- | --- |
| Main task, unfamiliar operation, or consequential action | Visible text; add an icon only if it adds recognition |
| Familiar utility in an obvious context, such as close, search, or row overflow | Icon-only can work with accessible name and appropriate target size |
| Ambiguous domain operation, such as reconcile, transfer, publish, or invite | Visible text; do not expect an abstract icon to explain the result |
| Status | Short text plus optional reinforcing icon/color |
| Label already clear and icon merely repeats it | Omit the icon |
| Decorative icon beside text | Hide the icon from assistive technology |

An icon-only control needs an action name, not an icon name: “Close filters,” not “X”; “Actions for Cedar House,” not “More horizontal.” Use Tooltip only as supplemental sighted discovery. A mobile layout should not indiscriminately hide all action labels. If icon ambiguity increases, allow wrapping or change the layout.
