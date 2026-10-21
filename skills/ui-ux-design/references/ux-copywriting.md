# Intentional UX copy

The governing principle is signal over noise: use the fewest words that preserve understanding, consequences, and a clear next action. This is a local product-writing policy informed by the sources below, not a requirement to adopt another organization's tone wholesale.

## Decide whether text is needed

Before adding a sentence, identify its job: name the object, guide the action, clarify scope, prevent a likely mistake, communicate a meaningful state, or explain recovery/consequences. If the surrounding layout, label, or state already does that job, remove the sentence. Whitespace is better than redundant explanation.

| Place | Add copy when | Omit when |
| --- | --- | --- |
| Page subtitle | It clarifies scope or a non-obvious task | It restates the page heading |
| Card description | The section's effect or content needs explanation | The title and content are already clear |
| Field hint | A real format, constraint, consequence, or example prevents errors | It says to enter the value already named by the label |
| Tooltip | It adds a short optional detail or useful shortcut | It repeats visible text or contains essential instructions |
| Empty-state description | The cause or next step is unclear | The title and action already explain both |
| Success notification | The operation's completion would otherwise be uncertain | The result is already visibly obvious and needs no further action |
| Confirmation | The consequence is costly, irreversible, or easy to misunderstand | It adds friction to an ordinary harmless action |

Optional hint text should remain short and close to the input. Put long instructions or essential consequences in ordinary visible content rather than forcing them into a hint or hover surface. [DWP hint-text guidance](https://design-system.dwp.gov.uk/guidance/hint-text)

## Voice and structure

Use familiar terms, active verbs, and sentence case unless the product has an established convention. Front-load the distinguishing information. Keep labels short; write complete sentences for explanations where they improve comprehension. Avoid implementation terms, promotional filler, “simply,” “just,” and unnecessary “you can.” Shorter is useful only while meaning survives. [Microsoft style and voice](https://learn.microsoft.com/en-us/style-guide/top-10-tips-style-voice)

Use one word for the same product concept across screens. Inspect existing terminology and localization resources. Do not alternate team/workspace/organization unless the product really distinguishes them. Keep user-facing state labels separate from raw enum names. Reuse shared terminology and formatting; do not centralize unrelated text just because its wording currently matches.

## Actions and navigation

An action label should predict the result: “Save changes,” “Send invitation,” “Download report,” or “Delete workspace.” Use “Continue” or “Next” for movement that does not complete the operation; reserve the final action for what it actually does. Prefer specific outcomes over “Submit,” “Proceed,” or “OK” when those are ambiguous. Navigation names describe destinations. Keep similar actions grammatically parallel. [GOV.UK button guidance](https://design-system.service.gov.uk/components/button/)

Icons follow [the text/icon decision table](themes-and-actions.md). Use visible text for unfamiliar or consequential actions. Accessible names should include any visible label and relevant object context; decorative icons should not add a second competing name. Do not explain an unclear icon with a paragraph when a short text label solves the problem.

## Errors and recovery

State the specific problem using the same terms as the field or task, then give a feasible correction. Distinguish missing data, format/constraint errors, permissions, and service failures. Avoid blame, technical exceptions, “Oops,” or generic “Invalid input.” If several errors are summarized, use consistent wording beside the fields and in the summary. Preserve input. [GOV.UK error-message guidance](https://design-system.service.gov.uk/components/error-message/)

Never invent a reason, retry guarantee, or success to make the copy sound reassuring. If the cause is unknown, say what failed and offer only supported next steps. A failed payment, submission, or save may require checking status before retrying; copy should reflect the actual operation's recovery behavior rather than promising that nothing happened.

## Empty, loading, and success states

Differentiate first use, zero matches, completed work, lack of access, and load failure. The next action should resolve that specific state. Use an illustration only when it helps explain or orient, not as a mandatory template slot. [Carbon empty-state patterns](https://carbondesignsystem.com/patterns/empty-states-pattern/)

Pending copy names the operation when it is not obvious: “Uploading 3 files” or “Saving changes.” Do not invent percentages or time estimates. Success copy confirms the actual result and adds details only when useful. A short inline state may be enough; do not announce every toggle with a toast. Keep important failures and recovery available after temporary notifications disappear.

## Confirmations and consequences

Use a concrete title and only the material consequence: what object changes, who is affected, and whether it can be undone. Use an explicit final action. Include quantities, dates, price, recipient, or scope when they change the decision. Do not write reassuring claims about security, privacy, delivery, permanence, or reversibility without product evidence.

Local examples below assume the stated product behavior is true:

| Weak or unnecessary | Better treatment |
| --- | --- |
| “Team members” / “Manage and view all of your team members here” | “Team members” with no subtitle |
| Email hint: “Please enter your email address below” | No hint unless there is a real constraint |
| “Submit” on an invitation form | “Send invitation” |
| “Invalid input” under Email | “Enter an email address in the format name@example.com” |
| “An error occurred” after saving | “Changes weren’t saved. Try again.” only if retry is safe and supported |
| “No data” after a search | “No matching invoices” + “Clear filters” when filters are the cause |
| “Success! Your settings have been successfully saved” | “Changes saved” only if feedback is needed |
| “Are you sure?” | “Delete Cedar workspace?” + the verified consequence + “Delete workspace” |
| Icon tooltip: “Trash can” | Action name: “Delete draft” |

## Final copy pass

Read the screen in task order. Remove repeated ideas; retain labels, constraints, and consequences. Check that the primary action is predictable, states are truthful, every recovery action works, and text remains understandable outside color/hover context. Verify pluralization, localization expansion, dates, currency, units, and truncation where relevant. Prefer explicit dates when relative wording could change the decision; never use a shortened label that becomes ambiguous merely to fit a rigid width.

Tooltips remain supplemental and noninteractive; essential explanation belongs in visible content. [Carbon tooltip guidance](https://carbondesignsystem.com/components/tooltip/usage/)
