# Interface copy rules

Sources: NN/g error-message guidelines (2023), Microsoft Writing Style Guide,
plain language guidance. Rules are condensed for review work.

## Buttons and links

| Do | Do not |
| :--- | :--- |
| Save changes | OK |
| Delete project | Yes |
| Send invite | Submit |
| View invoice | Click here |

- Verb first, object second. Three words is usually enough.
- Sentence case. No periods.
- The button that confirms a destructive dialog repeats the verb: "Delete
  project", never "Confirm".
- A link that opens a new tab or a file says so.

## Labels and help

- Visible label above the field, not placeholder only. Placeholders disappear
  on input and fail 3.3.2.
- Helper text answers the question the label raises: format, unit, limit.
- Use the user's word, not the database field. "Order number", not "order_ref".
- Avoid parentheses and asterisks for required fields. Mark optional fields
  when most are required.

## Errors

Three parts, in order:

1. **What happened**: "We could not save your changes."
2. **Why**: "The card expired."
3. **What to do**: "Update the payment method and try again."

| Bad | Better |
| :--- | :--- |
| Error 422 | We could not save the address. Postal code must be 5 digits. |
| Invalid input | Enter a phone number with the area code. |
| Oops! Something went wrong | Your file is larger than 10 MB. Choose a smaller file. |
| You entered the wrong date | Check-in cannot be before today. |

- No error codes in the message. Put the code in the log.
- No blame. "You entered" is fine only when the field is clearly the cause.
- Keep what the user typed. Never clear a form on error.
- Put the message next to the field, and move focus to the first error.

## Empty states

Say three things: what goes here, why it is empty, what to do.

> No invoices yet. Invoices appear here after your first payment. Create one now.

Not: "No data".

## Success and confirmation

Confirm the outcome and the next step.

> Invite sent to ada@example.com. They have 7 days to accept.

Not: "Success!"

## Destructive actions

Name the object, state the consequence, repeat the verb on the button.

> Delete invoice 2041? This removes the record for both of you. This cannot be
> undone.

## Notifications

Outcome first, detail second, action last.

> Payment failed. The card was declined. Update your payment method.

## Plain language

- Short sentences. One idea each.
- Active voice. Name the actor when it helps: "We saved your draft."
- Common words. Avoid "utilize", "leverage", "in order to".
- Numbers as digits, with units.
- No jargon the user would not say out loud.

## Consistency

- One verb per action across the product.
- One noun per object. Do not alternate between "board", "workspace" and
  "project" for the same thing.
- The same pattern for the same situation. Every error gets the same shape,
  every empty state gets the same shape.

## Localization and layout

- No string concatenation. Full sentences only.
- Leave about 30% extra space for longer languages.
- No text inside images or icons.
- Pluralization has a real case for 0 and 1. "0 items", not "0 item".

## Accessibility

- The visible label text is inside the accessible name (WCAG 2.5.3).
- Error text is linked to the field, not only shown in a toast.
- Do not rely on color or bold alone to mark a problem.
