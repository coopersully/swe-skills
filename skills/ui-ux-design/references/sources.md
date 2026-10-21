# Sources, provenance, and maintenance

The shadcn skill and component snapshot was researched and downloaded on 2026-09-10. Design philosophy research was added on 2026-09-30. The authored design policies express a preference for shared shadcn/Tailwind blocks, consistent styling, accessibility, and concise copy. They are a synthesis, not verbatim shadcn requirements or a claim of endorsement.

## Official skill download

- Official installation/discovery page: [shadcn Skills](https://ui.shadcn.com/docs/skills).
- Repository: [shadcn-ui/ui](https://github.com/shadcn-ui/ui).
- Pinned commit: [`3ba91b1cc83e1bbe4ab35a422ff2a694849c5048`](https://github.com/shadcn-ui/ui/tree/3ba91b1cc83e1bbe4ab35a422ff2a694849c5048).
- Downloaded skill directory: [`skills/shadcn`](https://github.com/shadcn-ui/ui/tree/3ba91b1cc83e1bbe4ab35a422ff2a694849c5048/skills/shadcn).
- Documentation source: [`apps/v4/content/docs`](https://github.com/shadcn-ui/ui/tree/3ba91b1cc83e1bbe4ab35a422ff2a694849c5048/apps/v4/content/docs).
- Bundled instructions: [upstream skill](../vendor/shadcn/upstream-skill.md), its rules, CLI, customization, registry, and MCP references.
- Upstream license: [MIT license and copyright notice](../vendor/shadcn/LICENSE.md).
- Original and bundled file hashes: [upstream manifest](upstream-manifest.json).

The repository was downloaded directly from the official GitHub origin using a shallow sparse checkout. All 11 upstream Markdown instruction files are bundled. The upstream entrypoint is renamed to `upstream-skill.md` so it remains a reference inside this skill rather than a second discoverable skill. Relative links in `customization.md` and `cli.md` are updated to that filename. Otherwise the bundled instruction content is preserved. Upstream agent metadata, artwork, and eval fixtures are not required by this derived skill and are not included.

The root entrypoint and local references refine upstream behavior for this workflow. [Project compatibility](project-compatibility.md) explicitly documents the important refinements: official registry default, optional copy slots, semantic control selection, proper labeling, correct color-variable mapping, current primitive bases, and preserving installed versions. The archived examples are not guaranteed drop-in code for every project.

## shadcn research map

The [component index](component-index.md) maps every distinct component-document name from the downloaded catalogs to an authored design guide and each available base-specific official page. There are 192 base-specific pages covering 65 distinct names. Review focused on purpose, composition, examples, documented variants, interaction, and API/version boundaries. The derived skill keeps decision guidance locally and fetches exact current APIs when used; it does not embed the entire documentation site.

| Topic | Primary sources |
| --- | --- |
| Catalog and screen building | [Components](https://ui.shadcn.com/docs/components), [Blocks](https://ui.shadcn.com/blocks), [Charts](https://ui.shadcn.com/charts) |
| Discovery and installation | [Skills](https://ui.shadcn.com/docs/skills), [CLI](https://ui.shadcn.com/docs/cli), [Registry](https://ui.shadcn.com/docs/registry) |
| Theme and shared styling | [Theming](https://ui.shadcn.com/docs/theming), bundled [customization](../vendor/shadcn/customization.md), [styling](../vendor/shadcn/rules/styling.md) |
| Composition and forms | [Field](https://ui.shadcn.com/docs/components/base/field), [Button Group](https://ui.shadcn.com/docs/components/base/button-group), [Card](https://ui.shadcn.com/docs/components/base/card), bundled [composition](../vendor/shadcn/rules/composition.md) |
| Library differences | [React Aria Button](https://ui.shadcn.com/docs/components/aria/button), [React Aria Select](https://ui.shadcn.com/docs/components/aria/select), [Radix Combobox](https://ui.shadcn.com/docs/components/radix/combobox), bundled [Base versus Radix](../vendor/shadcn/rules/base-vs-radix.md) |
| Recipes and version boundaries | [Data Table](https://ui.shadcn.com/docs/components/radix/data-table), [Date Picker](https://ui.shadcn.com/docs/components/radix/date-picker), [Chart](https://ui.shadcn.com/docs/components/radix/chart), [Typography](https://ui.shadcn.com/docs/components/radix/typography) |
| Feedback variants | [Base Toast](https://ui.shadcn.com/docs/components/base/toast), [Radix Sonner](https://ui.shadcn.com/docs/components/radix/sonner), [Radix legacy Toast](https://ui.shadcn.com/docs/components/radix/toast) |
| New conversation/flow components | [Message Scroller](https://ui.shadcn.com/docs/components/radix/message-scroller), [Marker](https://ui.shadcn.com/docs/components/radix/marker), [Questionnaire](https://ui.shadcn.com/docs/components/base/questionnaire) |

## UX writing and visual communication

- [Microsoft style and voice](https://learn.microsoft.com/en-us/style-guide/top-10-tips-style-voice): useful information first, plain language, sentence case, and editing out excess words.
- [GOV.UK Button](https://design-system.service.gov.uk/components/button/): action labels and clear destructive consequences.
- [GOV.UK Error Message](https://design-system.service.gov.uk/components/error-message/): specific, consistent, recoverable field errors.
- [DWP Hint Text](https://design-system.dwp.gov.uk/guidance/hint-text): optional hints with a concrete purpose and appropriate placement.
- [Carbon Button](https://carbondesignsystem.com/components/button/usage/): action hierarchy and meaningful icon-only controls. Its variant names and brand styling are not adopted.
- [Carbon Tooltip](https://carbondesignsystem.com/components/tooltip/usage/): supplemental short hints and choosing richer surfaces for interactive content.
- [Carbon Empty States](https://carbondesignsystem.com/patterns/empty-states-pattern/): state-specific orientation and next actions.

## Accessibility

Use [WCAG 2.2](https://www.w3.org/TR/WCAG22/) as the standard and [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/patterns/) as interaction guidance. The [accessibility reference](accessibility.md) links the specific Understanding pages for contrast, color, target size, keyboard/focus, reflow, drag alternatives, form names/errors, live status, and authentication. Primitive documentation remains relevant to actual component behavior.

## Maintenance

The [design principles and rubric](design-principles.md) records the additional first-hand Ive interview, Ryo Lu journal entries, Apple's WWDC25/WWDC26 design sessions, and Nielsen's progressive-disclosure guidance. Its operational rubric is a local synthesis; its ratings are not an external certification or a substitute for observing use. The Ryo Lu journal content was available through indexed search results; direct non-JavaScript page extraction returned an application shell.

For ordinary use, inspect the installed project and fetch only relevant current official docs. No scheduled update or network-dependent auto-hook is required.

When updating this skill, download the official skill from the same verified repository, pin the new commit, retain its license, and compare its instructions to the current snapshot. Preserve the authored workflow policies rather than replacing the root skill with upstream. Refresh the component index against all available bases, update affected decision guides and compatibility notes, record hashes/date, and validate relative links and frontmatter. Review conflicting examples against actual source/API before adopting them. Do not silently migrate any user project as part of maintaining this skill.

## Portable adaptation

Adapted into this collection on 2026-10-12. Personal-name requirements were removed; the official registry remains a workflow default, while existing project systems and explicit user choices take precedence. The vendored snapshot, license and recorded bundled hashes are unchanged. Historical research dates describe the original preparation, not a fresh verification of every external API or link.
