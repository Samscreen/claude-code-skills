# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

The skill that holds a module is in brackets after it, or before a list of them. If you don't have
that skill, say so and go on.

- `default-look` **See:** `dark-mode`, `data-visualization`, `type-and-fonts`, `visual-theme`; user-experience: `design-systems`.
- `visual-theme` **With:** `accessibility`: contrast thresholds and Windows contrast themes; `office-themes-and-charts` (business-apps): theme colors in Office files, and their contrast; `type-and-fonts`: text sizes and fonts named as tokens; `wall-displays` (user-experience): colors and contrast that hold up across a room. **See:** `default-look`; coding: `html-coding`; architecture: `tool-families`. **Leads to:** `dark-mode`, `data-visualization`; user-experience: `design-systems`.
- `dark-mode` **First:** `visual-theme`: color tokens and contrast that both modes share. **See:** `data-visualization`, `default-look`, `type-and-fonts`; business-apps: `office-themes-and-charts`; coding: `windows-desktop-apps`.
- `type-and-fonts` **With:** `visual-theme`: text sizes and fonts named as tokens. **See:** `dark-mode`, `data-visualization`, `default-look`; security: `software-licenses`; user-experience: `wall-displays`.
- `data-visualization` **First:** `choosing-charts`: which chart fits the data, before building it; `visual-theme`: color tokens and contrast that chart palettes come from. **With:** `accessible-charts`: color never alone, and data offered beside the chart; `readable-charts-and-dashboards`: labels, rounding and how many series to draw. **See:** `dark-mode`, `default-look`, `type-and-fonts`; business-apps: `office-themes-and-charts`; user-experience: `wall-displays`.
- `choosing-charts` **See:** `accessible-charts`; business-apps: `office-themes-and-charts`; data: `small-data-statistics`; user-experience: `wall-displays`. **Leads to:** `data-visualization`, `readable-charts-and-dashboards`.
- `readable-charts-and-dashboards` **First:** `choosing-charts`: which chart fits, before trimming and labeling it. **With:** `data-visualization`: labels, rounding and how many series to draw; `wall-displays` (user-experience): few figures and clear labels, seen from afar. **See:** `accessible-charts`; user-experience: `interface-patterns`.
- `accessible-charts` **First:** `accessibility`: keyboard and screen reader testing, and the standards. **With:** `data-visualization`: color never alone, and data offered beside the chart. **See:** `choosing-charts`, `readable-charts-and-dashboards`; business-apps: `office-themes-and-charts`, `pdf-from-code`.
- `accessibility` **First:** `html-coding` (coding): labels, headings, alt text and focus in the markup. **With:** `keyboard-and-commands` (user-experience): reaching and working every control from the keyboard; `pdf-from-code` (business-apps): tagged PDFs and the standard they have to meet; `visual-theme`: contrast thresholds and Windows contrast themes. **See:** user-experience: `gui-testing`, `progress-and-notifications`, `testing-with-people`, `usability-review`, `wall-displays`, `windows-and-dialogs`; coding: `internationalization`; house-style: `technical-reports`; business-apps: `word-documents`. **Leads to:** `accessible-charts`.
