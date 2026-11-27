---
name: components-and-states
description: >-
  Design and build components with every state and edge case: buttons, links, inputs and
  forms with validation, selects, checkboxes, navigation, tabs, menus, dialogs, toasts,
  tables and lists, cards, empty, loading, error and success states, and destructive
  actions with undo. Use when the user asks "design the form", "build a data table", "we
  need empty states", "add loading states", "make the buttons consistent", "fix the modal",
  or a project reaches gate G6. Not for page-level layout (use layout-and-spacing).
argument-hint: "[component, screen or project folder]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
---

# Components and states: where quality is won or lost

Most UIs look fine in the default state and fall apart everywhere else. Elite products design every state and make the most repeated components (lists, tables, forms) the most refined. Vercel designs empty, sparse, dense and error variants of every view. Airbnb components declare their required elements. Templates show only the happy path, a spinner, and a modal for every action.

## Before you start

1. Read `${CLAUDE_PLUGIN_ROOT}/references/house-rules.md`, the system tokens, and the flows with their error paths.
2. Read `references/state-matrix.md` (the states every component needs) and `references/usability-findings.md` (forms, errors, empty states, loading, with sources).
3. If the stack has a component library (shadcn, Radix, React Aria, Headless UI, MUI), build on its accessible primitives and restyle with tokens. Do not rebuild a dialog or a combobox from divs.

## Method

1. **Inventory.** List every component the screens need in `system/components.md`. Merge near-duplicates. Each has one job.
2. **State matrix.** For each component fill the matrix: default, hover, focus-visible, active or pressed, selected, disabled, read-only, loading, empty, error, success, and long-content and RTL variants. Each state must look different from the others. Hover is not just lower opacity.
3. **Buttons.** One primary, one secondary, one tertiary or ghost, one destructive. Labels are verbs that name the outcome. Loading keeps the button width and label (add a spinner, disable double submit). Minimum height 40 px desktop, 44 px touch. Icon-only buttons have an accessible name and a tooltip.
4. **Forms.** Visible label above every field (never placeholder as label). Hints under the label, not in the placeholder. Mark optional fields, not required ones (when most are required). Right input types and `autocomplete` values. Validate on blur, not on every keystroke. Error message next to the field, in text plus icon, saying what happened and how to fix it, keeping the user's input. On submit with errors, move focus to an error summary that links to each field. Never clear the form.
5. **Lists and tables.** Align numbers right with tabular figures, text left. Sticky header for long tables. Sort, filter and search for tables over about 20 rows. Row height by density. Truncate with a tooltip and the full value available. Bulk actions appear on selection. Empty, loading (skeleton rows) and error states designed. Keyboard navigation for data-heavy tools.
6. **Overlays by weight.** Tooltip for a label. Popover for light, non-blocking detail. Dialog only for blocking decisions, with focus trap, Esc to close and focus return. Toast for status, not for errors that need action. A new page for large tasks. Prefer undo over confirmation for reversible actions. Confirm only destructive, irreversible ones, and name the object ("Delete 'Q3 report'?").
7. **Empty states.** Say what will appear here, why it is empty, and one clear next action. For first use, show what good looks like (a sample, a template). Never a blank screen or a lone illustration with no action.
8. **Loading.** Nothing for under 1 s. Skeletons that match the final layout for page loads up to about 10 s. Spinner for 2 to 10 s actions in place. Progress with cancel for longer. Optimistic updates with undo when the server rarely fails.
9. **Navigation.** The current location is always visible (active state with more than colour alone). Breadcrumbs for deep hierarchies. Links are real anchors so new-tab and back work. Filters and tabs live in the URL.
10. **Build** with tokens only and semantic HTML. Run `slop_scan.py` and `page_audit.py` on the component gallery page (`build/components.html` or Storybook).

## Gate (part of G6)

- Every component in the inventory has a filled state matrix.
- Forms meet all of step 4.
- Every list and table has empty, loading and error states.
- No div or span used as a button or link.

## Acceptance tests

- `page_audit.py` on the gallery: no unlabeled field, no unnamed control, no target under 24 px, focus visible on all controls.
- `slop_scan.py`: no div-button, outline-none or icon-tile finding.
- Keyboard pass recorded: Tab reaches every control in a logical order, Enter and Space activate, Esc closes overlays, focus returns.

## Common mistakes

- A confirmation dialog for every action.
- Spinners that flash for 50 ms, or skeletons that do not match the content.
- Disabled submit buttons with no explanation. Prefer enabled buttons that show what is missing.
- Red error text far from the field, or errors that erase input.
- Tooltips as the only place important information lives.

## Output

- `system/components.md` (inventory and state matrices), `build/components.html` or the Storybook stories.

## References

- `references/state-matrix.md`: the state matrix template and per-component checklists.
- `references/usability-findings.md`: forms, errors, empty states, loading and Core Web Vitals research with sources.
