# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `default-look` **See:** `dark-mode`, `data-visualization`, `design-systems` (user-experience),
  `type-and-fonts`, `visual-theme`.
- `visual-theme` **With:** `accessibility`: contrast thresholds and Windows contrast themes;
  `office-themes-and-charts` (business-apps): theme colors in Office files, and their contrast;
  `type-and-fonts`: text sizes and fonts named as tokens; `wall-displays` (user-experience): colors
  and contrast that hold up across a room. **See:** `default-look`, `html-coding` (coding),
  `tool-families` (architecture). **Leads to:** `dark-mode`, `data-visualization`, `design-systems`
  (user-experience).
- `dark-mode` **First:** `visual-theme`: color tokens and contrast that both modes share. **See:**
  `data-visualization`, `default-look`, `office-themes-and-charts` (business-apps),
  `type-and-fonts`, `windows-desktop-apps` (coding).
- `type-and-fonts` **With:** `visual-theme`: text sizes and fonts named as tokens. **See:**
  `dark-mode`, `data-visualization`, `default-look`, `software-licenses` (security), `wall-displays`
  (user-experience).
- `data-visualization` **First:** `choosing-charts`: which chart fits the data, before building it;
  `visual-theme`: color tokens and contrast that chart palettes come from. **With:**
  `accessible-charts`: color never alone, and data offered beside the chart;
  `readable-charts-and-dashboards`: labels, rounding and how many series to draw. **See:**
  `dark-mode`, `default-look`, `office-themes-and-charts` (business-apps), `type-and-fonts`,
  `wall-displays` (user-experience).
- `choosing-charts` **See:** `accessible-charts`, `office-themes-and-charts` (business-apps),
  `small-data-statistics` (data), `wall-displays` (user-experience). **Leads to:**
  `data-visualization`, `readable-charts-and-dashboards`.
- `readable-charts-and-dashboards` **First:** `choosing-charts`: which chart fits, before trimming
  and labeling it. **With:** `data-visualization`: labels, rounding and how many series to draw;
  `wall-displays` (user-experience): few figures and clear labels, seen from afar. **See:**
  `accessible-charts`, `interface-patterns` (user-experience).
- `accessible-charts` **First:** `accessibility`: keyboard and screen reader testing, and the
  standards. **With:** `data-visualization`: color never alone, and data offered beside the chart.
  **See:** `choosing-charts`, `office-themes-and-charts` (business-apps), `pdf-from-code`
  (business-apps), `readable-charts-and-dashboards`.
- `accessibility` **First:** `html-coding` (coding): labels, headings, alt text and focus in the
  markup. **With:** `keyboard-and-commands` (user-experience): reaching and working every control
  from the keyboard; `pdf-from-code` (business-apps): tagged PDFs and the standard they have to
  meet; `visual-theme`: contrast thresholds and Windows contrast themes. **See:** `gui-testing`
  (user-experience), `internationalization` (coding), `progress-and-notifications`
  (user-experience), `technical-reports` (house-style), `testing-with-people` (user-experience),
  `usability-review` (user-experience), `wall-displays` (user-experience), `windows-and-dialogs`
  (user-experience), `word-documents` (business-apps). **Leads to:** `accessible-charts`.
