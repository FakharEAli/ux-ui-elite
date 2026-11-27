# State matrix

Copy this table into `system/components.md` for each component. Every applicable cell must describe a visible, distinct treatment. "Same as default" is a defect unless the state cannot occur.

| State | Visual | Behaviour | Accessibility |
|---|---|---|---|
| Default | | | role, name |
| Hover (pointer only) | | | not the only signal |
| Focus-visible | 2 px ring, 2 px offset, 3:1 against neighbours | appears instantly, no transition | never removed |
| Active / pressed | scale about 0.97 or darker fill | | |
| Selected / current | more than colour: weight, indicator, icon | | aria-selected, aria-current |
| Disabled | lower contrast, still 3:1 for the label if it carries meaning | explain why nearby | aria-disabled when it must stay focusable |
| Read-only | | value selectable and copyable | |
| Loading | label kept, spinner added, width fixed | double submit blocked | aria-busy, live status text |
| Empty | what goes here, why, one action | | |
| Error | text plus icon, next to the field, cause and fix | input kept | aria-invalid, aria-describedby |
| Success | confirm outcome and next step | | live region |
| Long content | truncation with full value on demand, or wrap | | full text available to screen readers |
| RTL and translation | mirrored layout, 30 to 40 percent longer strings | | lang attributes |

## Per-component checklists

**Button**: one primary per view, verb plus object label, 40 px minimum height (44 touch), loading keeps width, icon-only has a name and tooltip, destructive variant only for destructive actions.

**Text input**: label above, hint under label, `autocomplete`, right `type` and `inputmode`, 16 px text on mobile, 3:1 border against the background, error below, character count only when there is a limit.

**Select and combobox**: native select for short lists. Combobox with search for long lists (ARIA combobox pattern). Show the selected value clearly. Keyboard: arrows, type-ahead, Enter, Esc.

**Checkbox, radio, switch**: label clickable, 24 px hit area minimum (44 touch), switch only for instant-effect settings, radios for one of a few, checkboxes for many.

**Tabs**: ARIA tabs pattern, arrows move between tabs, the active tab shown by more than colour, the tab state in the URL when it is a view.

**Menu and popover**: opens from its trigger, Esc closes and returns focus, arrows move, first item focused on open by keyboard.

**Dialog**: native `dialog` or a tested primitive, focus trapped, Esc closes, focus returns to the trigger, a clear title, the primary action on the trailing side by platform convention, no dialog inside a dialog.

**Toast**: status only, auto-dismiss 4 to 8 s unless it has an action, pause on hover and focus, live region polite, never the only place an error is shown.

**Table**: header cells with scope, numbers right-aligned tabular, sticky header, sort indicators with aria-sort, row selection with a header checkbox, empty, loading (skeleton rows) and error states, responsive behaviour decided (scroll in box or stacked rows).

**Card**: only when the card is the interaction or groups mixed content. One link target per card, or clear separate actions. No nested cards.

**Navigation**: current page marked with aria-current, skip link, visible on desktop, 3 to 5 items in a mobile tab bar, labels with icons (icons alone only for universal symbols).

**Empty state**: headline saying what will be here, one line why it is empty, one primary action, optional sample or template. No blank screen, no lone illustration.

**Skeleton**: matches the final layout exactly, subtle shimmer or none (respect reduced motion), shown only after about 300 ms to avoid flashing.
