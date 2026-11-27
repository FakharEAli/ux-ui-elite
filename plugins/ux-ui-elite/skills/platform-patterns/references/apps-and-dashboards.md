# Apps and dashboards (OPERATE)

## Start from the decision
A dashboard exists to change a decision. Write, for each view: who looks at it, how often, and what they decide after looking. Every element must serve that decision. If it does not, cut it.

## Key numbers
- Three to five. Each with: the value (large, tabular), the label (small, muted), the period, a comparison that means something (against target or the same period last year), and what good looks like.
- Emphasise values over labels.
- A delta needs context. "+12.5% from last month" alone is boilerplate. "+12.5 percent against a 10 percent target" is information.
- Link each number to the detail behind it.

## Charts
- Use the simplest chart that answers the question: bars for comparison, lines for change over time, a table when people need exact values.
- One highlight colour for the point that matters, the rest neutral.
- Direct labels over legends. Start bar axes at zero. Gridlines light.
- Hover or focus shows values and dims other series. Keyboard and screen reader access to the data (a table alternative).
- Data colours from the system scale, equal lightness for categories, checked for colour-blind users.

## Tables
First-class component. See the state matrix. Compact density for experts. Sticky headers, sort, filter, search, saved views, bulk actions, column choice for wide data, CSV export when people take data elsewhere.

## Navigation and layout
- Global chrome first (sidebar or top bar), designed and tested before views.
- Current location always visible. Workspace and account switching where needed.
- Command palette and keyboard shortcuts for frequent actions, shown in menus and tooltips.
- Respect the user's density and theme choices.

## States
Every view: first use (empty with a sample), loading (skeleton matching layout), partial data, error (what failed, data safe, retry), no permission (who to ask), offline where relevant, and huge data (10,000 rows, very long names).

## Speed
- Optimistic updates with undo for common actions.
- Prefetch the next likely view. Keep previous data on screen while new data loads.
- Inline editing for small changes instead of opening a form.

## Common dashboard slop
Sidebar plus four KPI cards with arrows plus a line chart plus a table, all identical cards with equal weight. Default chart colours (#8884d8). Delta copy with no target. Missing empty and error states. Icons with no meaning. A dark theme chosen because it is a tool.
