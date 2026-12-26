# Tables and grids

Read this for a table people work in all day: what goes in the columns, sorting, filtering, a
header and first column that stay put, editing in place, which keys work, whether it's a table or
a grid to a screen reader, and which component to choose on the web, in Qt and on Windows.

Fields, labels and errors are `forms`'; one list per subject, and empty or failed views,
`interface-patterns`'; moving columns people know, `changing-a-layout`'s. Shortcuts in general are
`keyboard-and-commands`'; charts and color the `visual-design` skill's; table markup and focus
`html-coding`'s, in `coding`.

## Rules

1. **Start from what people do with the rows:** find one, compare several, change one, or act on
   many, the four tasks NN/g lists. Find needs a filter, compare needs frozen columns, and acting on
   many needs checkboxes and a count of what's selected.
2. **Put a name a person recognizes in the first column,** not a generated ID (fact
   `tbl-nng-first`). Text goes left, numbers right with the same decimals, and the unit in the
   header.
3. **Keep the header and that first column in view** when the table is larger than the window (fact
   `tbl-nng-first`), and keep the focused cell out from under them (the CSS below).
4. **Sort from a real button in the header,** with `aria-sort` on the sorted column alone and an
   arrow whose shape changes, not only its color (fact `tbl-apg-sort`). Keep the order after a
   save: a row that jumps away looks lost (our practice).
5. **Show that a filter is on, in words, beside the count:** "Late orders: 12 of 340", with one
   button to clear it. Say how many columns are hidden (fact `tbl-nng-hidden`).
6. **Offer a way to move and hide columns without dragging:** a list with Up, Down and a
   checkbox. WCAG 2.2 asks for an alternative to any drag (fact `tbl-wcag-drag`).
7. **On the web, use a `<table>` until people edit cell by cell.** Links, buttons and checkboxes in
   cells are fine in a table, each a Tab stop (fact `tbl-apg-tabstops`). Take on `role="grid"` only
   with all its keys, because the role alone promises keys that aren't there.
8. **Edit in the cell for short values in a narrow table,** and in a panel beside it for a whole
   record (fact `tbl-nng-edit`). A modal hides the rows people check against.
9. **Decide what happens to an open edit** when someone clicks Save, another cell or another
   window, and test it. AG Grid keeps the edit open and unsaved by default (fact `tbl-ag-blur`).
10. **Tell people what Tab and Enter do if it isn't what the platform does,** and give every grid a
    key that leaves it.

### A sticky header and column that don't hide focus

```html
<div class="table-scroll" role="region" aria-labelledby="jobs-title" tabindex="0">
  <table>
    <caption id="jobs-title">Open jobs</caption>
    <thead>
      <tr>
        <th scope="col" aria-sort="ascending"><button type="button">Job</button></th>
        <th scope="col"><button type="button">Due</button></th>
      </tr>
    </thead>
    <tbody>
      <tr><th scope="row">J-1001</th><td><a href="/jobs/1001/due">Jan 14</a></td></tr>
    </tbody>
  </table>
</div>
```

```css
.table-scroll { overflow: auto; max-block-size: 70vh; scroll-padding: 2.5rem 0 0 12rem; }
table { border-collapse: separate; border-spacing: 0; }
th, td { background: Canvas; border-block-end: 1px solid; }
thead th { position: sticky; inset-block-start: 0; z-index: 1; }
tbody th { position: sticky; inset-inline-start: 0; min-inline-size: 10rem; }
thead th:first-child { inset-inline-start: 0; z-index: 2; }

@media print {
  .table-scroll { overflow: visible; max-block-size: none; }
}
```

```js
document.querySelector(".table-scroll").addEventListener("focusin", (event) => {
  event.target.closest("th, td")?.scrollIntoView({ block: "nearest", inline: "nearest" });
});
```

The `scroll-padding` is the header's height and the frozen column's width, plus some room. It goes
on the box that scrolls, not on the page (fact `tbl-c43`). The script is for sideways moves:
Chromium leaves a link where it is while part of it shows. The corner cell needs the highest
`z-index`.

### Choosing a component

| Where | Need | Choice |
|---|---|---|
| Web | Read, sort and filter up to about a thousand rows | A plain `<table>` |
| Web | The same, with your own markup and more features | TanStack Table 9: logic only, so roles, keys and looks are yours (fact `tbl-tanstack`) |
| Web | Spreadsheet-like editing, frozen columns, many thousands of rows | AG Grid Community, MIT; Enterprise needs a paid license (fact `tbl-ag-version`) |
| Web | A smaller editable grid | Tabulator 6.7.1, MIT, with its keyboard gaps filled (fact `tbl-tabulator`) |
| WinUI 3 | Any data grid | `WinUI.TableView`, a community project: Microsoft's own DataGrid is deprecated (facts `tbl-wct`, `tbl-tableview`) |
| Qt Widgets | Any data grid | `QTableView`; a frozen column is a second view laid over the first (fact `tbl-qt-frozen`) |

## Mistakes

- **`role="grid"` on a table with no arrow keys.** A screen reader passes keys to the page there,
  and people hear only what takes focus (fact `tbl-apg-mode`).
- **A grid that draws only the visible rows, with nothing said about it.** The browser's find
  misses the rest: with 500 rows, AG Grid had 16 in the page. Give it a search box.
- **Printing the scrolling box.** Without the print rule above, 8 of 40 rows came out.
- **`border-collapse: collapse` with a sticky header.** The line under it scrolled away in our test.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Focus hidden | Shift+Tab from the table's end: a focused cell under the header or first column | `BLOCKER` | `scroll-padding` on the scrolling box |
| Sorting by mouse only | A click handler on `<th>`, no button | `BLOCKER` | A button in the header; `aria-sort` |
| Grid role without its keys | `role="grid"`; press the arrows, Home and End | `BLOCKER` | The keys, or a plain table |
| Edit lost on Save | Type in a cell, click Save without leaving it, reload | `BLOCKER` | Commit on leaving the cell, or before saving |
| Drag only | Columns or rows that move by dragging alone | `GAP` | A list with Up and Down |
| Silent filter | Filter, reload, look for a word that says so | `GAP` | The filter's name and count |
| ID first | A generated number in the first column, frozen | `GAP` | The name people use |
| Deprecated grid | `CommunityToolkit.WinUI.UI.Controls.DataGrid` | `DRIFT` | The choices above |
| Rows a reader can't reach | A grid that draws only visible rows | `UNVERIFIABLE-HERE` | Try screen readers |

## Why

### Table or grid

- **The reason:** in a table, a screen reader's own table keys work and Tab reaches each link. A
  grid is one Tab stop, so 40 rows of links don't cost 40 presses, but the arrow keys, Home and End
  are yours to write (fact `tbl-apg-grid`).
- **What others do:** grid libraries set the role and most keys. Tabulator 6.7.1 sets the role, but
  its keys work only on editable cells (fact `tbl-tabulator`), and its sortable headers took no
  focus in our test.
- **What it costs:** testing in each screen reader. AG Grid says readers announce it differently,
  and that settings which help are off for speed (fact `tbl-ag-off`).
- **When to choose differently:** people who move cell by cell all day need a grid even where few
  cells are edited.

### Keys for moving and saving

The toolkits disagree, so match the one your users know, and say so on the screen:

| | Tab | Enter on a cell being edited |
|---|---|---|
| WPF `DataGrid` | Next cell; leaves after the last one | Saves, moves down (fact `tbl-wpf-enter`) |
| Qt `QTableView` | Next cell; `setTabKeyNavigation(False)` lets Tab leave | Saves, stays |
| AG Grid | Next cell | Saves, stays |
| Web grid pattern | Leaves the grid | Saves, and may move |

The Qt and AG Grid rows were tried in PySide6 6.12.1 and AG Grid 37.0.0.

### Frozen parts and hidden focus

Measured in Chromium 158 on 2026-12-26, with 40 rows and 12 columns of links:

| Tabbing backward | Links fully hidden | Partly hidden |
|---|---|---|
| No `scroll-padding` | 165 of 484 | 91 |
| With it | 0 | 40 to 80, by up to 62 pixels |
| With it and the script | 0 | 0 |

Tabbing forward hid nothing, which is why the fault gets missed. WCAG's level AA asks only that
some of the focused control shows, so the padding alone passes.

- **What it costs:** two sizes to keep in step with the header and column. A table that fits the
  window doesn't need it.

### How many rows

In the same browser, a plain table of 12 columns took this long to redraw:

| Rows | Build | Sort | Filter |
|---|---|---|---|
| 1,000 | 0.3 s | 0.3 s | 0.1 s |
| 5,000 | 1.4 s | 0.8 s | 0.1 s |
| 20,000 | 4.2 s | 3.5 s | 0.3 s |

That's a small cloud machine, so measure yours. Past a few thousand rows, filter on the server or
page first. Drawing only the visible rows comes last: it costs find, printing and some of what a
screen reader can reach.

### Stripes

- **The evidence:** three online studies by one author. The first (244 people) found no steady gain
  (fact `tbl-zebra-1`). The second (2,276) found better answers on three of eight questions and
  harm on none. In the third, single stripes were the most liked, at 31% (fact `tbl-zebra-2`).
- **What it costs:** a stripe competes with the colors for selected, late and edited rows, so use
  a thin line there.
- **When to choose differently:** wide rows with few states can have stripes.

**No screen reader was run for this module.** Roles and names were read in Chromium's
accessibility tree, which isn't what a reader says.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `tbl-nng-first` | A readable first column; frozen headers in a large table | [Data tables](https://www.nngroup.com/articles/data-tables/) | "The (default) first column should be a human-readable record identifier" and "(if the table is larger than the screen)" | 2026-12-26 | 2027-12-26 |
| `tbl-nng-hidden` | Active filters and hidden columns are shown | [Data tables](https://www.nngroup.com/articles/data-tables/) | "there should be a clear visual indication that filters are active" and "signal to users that some columns are hidden" | 2026-12-26 | 2027-12-26 |
| `tbl-nng-edit` | Editing in place suits narrow tables; people look at other rows as they edit | [Data tables](https://www.nngroup.com/articles/data-tables/) | "This solution works only if the table is narrow." and "users refer to existing data in other records while they edit a record" | 2026-12-26 | 2027-12-26 |
| `tbl-apg-grid` | A grid suits editable tables, and is one Tab stop | [Grid pattern](https://www.w3.org/WAI/ARIA/apg/patterns/grid/) | "particularly useful if the tabular information is editable or interactive" and "Only one of the focusable elements contained by the grid is included in the page tab sequence." | 2026-12-26 | 2027-12-26 |
| `tbl-apg-mode` | In a grid, a reader hears focusable things and their labels | [Grid pattern](https://www.w3.org/WAI/ARIA/apg/patterns/grid/) | "a screen reader user hears only focusable elements and content that labels focusable elements" | 2026-12-26 | 2027-12-26 |
| `tbl-apg-tabstops` | In a table, every control is a Tab stop | [Grid pattern](https://www.w3.org/WAI/ARIA/apg/patterns/grid/) | "All focusable elements contained in a table are included in the page tab sequence." | 2026-12-26 | 2027-12-26 |
| `tbl-apg-sort` | `aria-sort` on the sorted header; its text is a button | [Sortable table](https://www.w3.org/WAI/ARIA/apg/patterns/table/examples/sortable-table/) | "the header text of sortable columns is wrapped in a button element" | 2026-12-26 | 2027-12-26 |
| `tbl-wcag-drag` | 2.5.7: a drag has a simple pointer alternative | [WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html) | "For any action that involves dragging, provide a simple pointer alternative." | 2026-12-26 | 2027-12-26 |
| `tbl-c43` | `scroll-padding` is a sufficient technique for focus not obscured | [C43](https://www.w3.org/WAI/WCAG22/Techniques/css/C43) | "Using CSS scroll-padding to un-obscure content" | 2026-12-26 | 2027-12-26 |
| `tbl-ag-version` | AG Grid Community 37.0.0 (2026-12-09), MIT | [npm](https://registry.npmjs.org/ag-grid-community) | "\"latest\":\"37.0.0\"" | 2026-12-26 | 2027-03-26 |
| `tbl-ag-blur` | By default an edit stays open when focus leaves the grid; `stopEditingWhenCellsLoseFocus` ends it | [Editing](https://www.ag-grid.com/javascript-data-grid/cell-editing-start-stop/) | "By default, the grid will not stop editing the currently editing cell when the cell loses focus, unless another cell is clicked on." | 2026-12-26 | 2027-06-26 |
| `tbl-ag-off` | AG Grid's accessibility options are off by default; readers differ | [Accessibility](https://www.ag-grid.com/javascript-data-grid/accessibility/) | "These options are off by default because they cost performance or change behaviour." and "the same grid can be announced differently by different readers" | 2026-12-26 | 2027-06-26 |
| `tbl-tanstack` | TanStack Table 9.3.8 (2026-12-25), MIT, headless | [npm](https://registry.npmjs.org/@tanstack/table-core) | "\"latest\":\"9.3.8\"" | 2026-12-26 | 2027-03-26 |
| `tbl-tabulator` | Tabulator 6.7.1, MIT; arrow keys reach only editable cells | [npm](https://registry.npmjs.org/tabulator-tables), [Navigation](https://www.tabulator.info/docs/6.x/navigation) | "\"latest\":\"6.7.1\"" and "Navigation commands will only focus on editable cells, that is cells with an editor" | 2026-12-26 | 2027-06-26 |
| `tbl-wct` | The toolkit's DataGrid is deprecated for DataTable or WinUI.TableView | [DataGrid](https://learn.microsoft.com/en-us/dotnet/communitytoolkit/archive/windows/datagrid) | "The DataGrid control has been deprecated in favor of alternatives." and "we recommend using the DataTable or WinUI.TableView component" | 2026-12-26 | 2027-06-26 |
| `tbl-tableview` | WinUI.TableView 2.0.0, MIT | [NuGet](https://api.nuget.org/v3-flatcontainer/winui.tableview/2.0.0/winui.tableview.nuspec) | "MIT" | 2026-12-26 | 2027-06-26 |
| `tbl-wpf-enter` | WPF: Enter commits and moves down | [DataGrid keys](https://learn.microsoft.com/en-us/dotnet/desktop/wpf/controls/default-keyboard-and-mouse-behavior-in-the-datagrid-control) | "moves the focus to the cell directly below the current cell" | 2026-12-26 | 2027-12-26 |
| `tbl-qt-frozen` | Qt freezes a column with a second view over the first | [Qt example](https://doc.qt.io/qt-6/qtwidgets-itemviews-frozencolumn-example.html) | "we use two views on the same model" | 2026-12-26 | 2027-12-26 |
| `tbl-zebra-1` | Jessica Enders (2008-05-06): no steady gain | [A List Apart](https://alistapart.com/article/zebrastripingdoesithelp/) | "no evidence that zebra striping consistently improves the accuracy or speed of tasks" | 2026-12-26 | 2027-12-26 |
| `tbl-zebra-2` | Jessica Enders (2008-09-10): more accurate on three of eight questions; single stripes most preferred | [A List Apart](https://alistapart.com/article/zebrastripingmoredataforthecase/) | "for three of the eight questions, the striped version yielded a more accurate response" and "31% of participants rated it" | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/patterns/grid/), WCAG 2.2 | Roles, keys, sorting, dragging, focus | W3C document license: short quotes |
| NN/g; A List Apart | Tasks, columns, editing; the stripe studies | Not stated: facts in our own words, short quotes |
| AG Grid, Tabulator and Qt docs; Microsoft Learn | Keys, defaults, deprecation | Not checked: facts in our own words, short quotes |
| [npm](https://registry.npmjs.org/ag-grid-community) and [NuGet](https://www.nuget.org/packages/WinUI.TableView) | Versions and licenses | Registry data |
