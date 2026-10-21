# Project compatibility and upstream refinements

Read before introducing components or changing their behavior. The bundled upstream files are a reference snapshot, not permission to replace project conventions or skip implementation checks.

## Establish the installed contract

Inspect `components.json`, actual source exports/imports, dependency versions, and the nearest existing usage. shadcn distributes source; projects may retain older wrappers or deliberately mix underlying primitives. `base` guides discovery, but the actual component implementation decides accepted props. Current docs do not make a project on an older release incorrect.

Use the existing package runner and aliases. Locate the actual shared UI package in a monorepo; do not create another `components/ui` inside one app when a shared package already owns it. Use the existing `cn` import, whether a local utility, workspace export, or the newer `cn` package. Do not trigger a migration just to normalize imports.

Fetch `shadcn docs <components...>` URLs, inspect installed code, and consult linked primitive docs for controlled state, keyboard interactions, or ambiguous examples. If docs and installed types disagree, preserve compatibility and check the version-specific official API. Never resolve the mismatch with `any`, fake props, or a silent dependency upgrade.

## Base-specific boundaries

| Area | Radix | Base UI | React Aria |
| --- | --- | --- | --- |
| Custom trigger | Usually `asChild` with one appropriate child | Usually `render`; use `nativeButton={false}` when documented for non-button rendering | Inspect that wrapper's React Aria composition; do not assume either mechanism |
| Link styled as Button | Compose a real anchor/router Link through supported `asChild` | Render a real link using supported `render`/`nativeButton` API | Official docs prescribe a real link styled with `buttonVariants`; Button applies button semantics |
| Select item identity/state | Commonly string `value` and `onValueChange` | Items/labels and potentially object or multiple values; inspect root/value API | Item `id`, selection keys and React Aria callbacks; inspect local adapter |
| ToggleGroup / Accordion | Commonly `type="single"` or `"multiple"`; value shapes depend on mode | Boolean multiple mode and array-based group values in current wrappers | Read exact wrapper; do not transplant Radix props |
| Disabled/invalid/loading | Usually `disabled`/`aria-invalid`; don't invent `isLoading` | Inspect inherited props and DOM attributes | Often `isDisabled`, `isInvalid`, `isPending`, `onPress`; verify supported props |
| Toast | Sonner for new current work | Current `toast` wrapper and `toast.add(...)` | Sonner for current work |

Current Radix-catalog Combobox is itself based on Base UI; historical Radix projects may use the Popover + Command recipe. Current React Aria has its own implementation. A global base is not proof of every individual primitive's origin.

Current data-table documentation uses newer TanStack APIs. An existing v8 table must use its v8 API unless a migration is requested. The same principle applies to Recharts, DayPicker, Resizable, form libraries, and the Tailwind major version. `DataTable` and `DatePicker` are documented recipes, not universal installed exports. Typography is a set of styles, not a guaranteed `Typography` component.

## Local refinements of the bundled skill

- **Registry choice:** use `@shadcn` by default, as this skill's default when no project or user preference overrides it. Search community items only for a real gap or a requested source. Do not pause for redundant registry confirmation.
- **Forms:** prefer current `FieldGroup`/`Field` composition for new forms. Preserve an established accessible `Form`/`FormField` integration on older screens unless changing it is necessary. Do not rebuild the form stack for a label fix.
- **Selection:** `RadioGroup` for one submitted answer; `Checkbox` for independent submitted answers; `ToggleGroup` for toggled tool/view state; `Tabs` for switching panels. Upstream's short option-count rule does not override semantics.
- **Optional content:** Card/Empty/Dialog descriptions, icons, and footers exist when useful. Never manufacture redundant text to populate an optional slot. Overlay titles/accessibility names remain required.
- **Labels:** abbreviated upstream examples can omit associations. Always supply real `id`/`htmlFor` or supported labeling props, and associate descriptions/errors. Prefer actionable `FieldError` text over the snapshot's vague validation examples.
- **Styling:** call-site layout is normal; visual variation belongs in shared tokens, variants, or reusable blocks. Respect documented CSS variable hooks such as `--card-spacing` without scattering per-card overrides.
- **Colors:** a foreground token is not guaranteed to contrast against every surface. Validate the actual pair. Do not assume `success`, `warning`, `info`, `surface`, or `destructive-foreground` exists in every project. A negative number is not inherently an error.
- **Tailwind color formats:** if a CSS variable already holds `oklch(...)`, map it with `var(--token)`. Do not wrap that whole value in another `oklch(...)`. Channel-only variables require the project's matching color-function mapping. See [themes](themes-and-actions.md).
- **Loading:** do not universally prohibit inherited primitive pending props. Use only supported props, a truthful busy state, and an accessible indication. Current Base/Radix Button examples compose Spinner; React Aria can differ.
- **Discovery:** the archived skill's special shell interpolation is reference text. Explicitly run `info` when needed; do not claim it already ran.

## Installing or updating

Search `@shadcn` for a task/category and view the actual result before adding it. Use `add <item> --dry-run` and appropriate `--diff` inspection for existing destinations. Inspect all added files, dependencies, aliases, icons, and demo content. Preserve project-specific exports and behavior. A block is source to adapt, not a finished product integration.

Use approved, matching registry items and install only what the task needs. Do not run `add --all`, overwrite customized files, apply a preset, or switch bases as a shortcut for screen design. A requested update can be merged into local source without discarding local modifications. Existing authorization is sufficient for routine changes; clarify only genuinely unresolved scope or destructive replacement.

Official references: [skills](https://ui.shadcn.com/docs/skills), [CLI](https://ui.shadcn.com/docs/cli), [components.json](https://ui.shadcn.com/docs/components-json), [package imports](https://ui.shadcn.com/docs/package-imports), [React Aria Button](https://ui.shadcn.com/docs/components/aria/button), [Radix Combobox](https://ui.shadcn.com/docs/components/radix/combobox), [Data Table](https://ui.shadcn.com/docs/components/radix/data-table).
