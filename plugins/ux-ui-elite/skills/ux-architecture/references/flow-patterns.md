# Flow patterns

Proven patterns with the rule behind each. Sources are in `${CLAUDE_PLUGIN_ROOT}/references/research/R3-ux-science.md` and R2.

## Sign-up and onboarding
- Ask only what the first success needs. Everything else comes later, in context.
- Offer passkeys or social sign-in where the audience uses them, plus email. Allow paste and password managers (WCAG 3.3.8).
- Show the product before the account wall when possible (a demo workspace, sample data).
- Onboarding is the first success, not a tour. A checklist of three to five real tasks beats a carousel of feature slides.
- Empty states teach: what goes here, one action, a sample or template.
- Measure: time to first value, activation rate.

## Navigation and search
- Top destinations visible, not hidden. Mobile tab bar with 3 to 5 items. Desktop sidebar for apps with many sections.
- Current location always shown (active state, breadcrumbs for depth).
- Search: visible field on content-heavy products, scoped results, typo tolerance, recent searches, an empty result page that suggests next steps.
- Command palette for expert tools (Cmd or Ctrl plus K), never as the only route.

## Data tables and lists
- Sort, filter and search over about 20 rows. Filters and sort live in the URL.
- Bulk actions appear on selection. Row actions on hover and always available by keyboard.
- Pagination or load more for lists people scan. Infinite scroll only for feeds, never when users need the footer or to return to a place.
- Save views for repeat work.

## Multi-step forms and wizards
- One thing per page for public and anxious users (GOV.UK). Group related fields for experts.
- Show progress as steps with names, not just a bar.
- Check your answers page before submit, with change links.
- Save and return for anything longer than five minutes.
- Never lose data on back, refresh or error.

## Checkout (Baymard)
- Total cost (delivery, tax, fees) visible before the payment step. Extra costs are the top abandonment reason (about 40 percent of abandoners).
- Guest checkout. Account creation after purchase.
- 7 to 8 form fields is achievable. The average US checkout has about 15.
- Address lookup, the right keyboards, `autocomplete` attributes.
- Delivery date, returns and security reassurance next to the payment button.

## Destructive and irreversible actions
- Prefer undo (a toast with Undo for 5 to 10 s) over a confirmation dialog for reversible actions.
- Confirm only irreversible ones, name the object, make the destructive button say the verb.
- For high-stakes deletes (a whole workspace), ask the user to type the name.

## Settings
- Group by user goal, not by system component. Search inside settings when there are many.
- Save automatically with a visible saved state, or one clear Save per section. Never both.

## Notifications
- Default to fewer. Let users choose channels and frequency at the moment they first matter.
- Every notification links to the exact place it is about.

## Errors and recovery
- Prevent first: constraints, defaults, inline hints, disabled impossible options with a reason.
- Error messages: what happened, why if helpful, how to fix it, next to the field. Keep the input.
- System errors: say whether data is safe, retry automatically when safe, offer a manual retry and a way to get help.

## Response time and loading
- Under 100 ms feels instant. Under 1 s keeps flow. Over 10 s loses attention.
- No indicator under 1 s. Skeletons for page loads. Spinner for 2 to 10 s actions. Progress with cancel for longer.
- Optimistic updates with undo when failure is rare.
