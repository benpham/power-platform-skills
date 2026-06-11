# Canvas App Plan

## Mode
CREATE

## App Requirements
Build an employee directory with a list of employees and a profile page showing their info, skills, and recent activity.

User preferences (from wizard):
- Target users & device: All staff on desktop (data-dense, multi-column, keyboard-friendly; AutoLayout responsive)
- Aesthetic direction: Bold & high-contrast, with a dark/light mode toggle
- Features: Employee list with search + clickable cards; profile page with info, skills (badges), recent activity feed

## Working Directory
/Users/benpham/Projects/CanvasPluginTest/power-platform-skills/employee-directory

## Discovery Summary
- Controls available: 122 — notable for this app: `Avatar`, `Badge`, `Gallery`, `ModernTextInput`, `Toggle`, `ModernText`, `Button`, `GroupContainer`.
- Data sources: none connected — all data is mock data seeded in `App.OnStart`.
- Connectors: none connected.

## Data Source Schemas
No connected data sources. All data is local collections seeded in `App.OnStart` (already written to `App.pa.yaml`). Collection shapes:

### colEmployees (8 records)
| Field | Power Fx type | Notes |
|-------|---------------|-------|
| Id | Number | Unique employee id |
| Name | Text | Full name |
| Title | Text | Job title |
| Department | Text | One of: Engineering, Design, Data & AI, Sales, People |
| Email | Text | |
| Phone | Text | |
| Location | Text | City, region |
| Initials | Text | 2-char avatar fallback |
| Skills | Table of `{Skill: Text}` | Render each row as its own Badge chip — iterate with a nested Gallery whose `Items` is `ThisItem.Skills` (Directory) or `gblSelectedEmployee.Skills` (Profile) |

### colActivity (17 records)
| Field | Power Fx type | Notes |
|-------|---------------|-------|
| Id | Number | |
| EmployeeId | Number | Foreign key to colEmployees.Id |
| Action | Text | Short verb phrase (e.g. "Shipped release") |
| Detail | Text | One-line description |
| When | DateTime | Activity timestamp (seeded relative to Now()) |

## API Details
No connectors used.

## Screens
| Screen | File | Purpose | Key Controls |
|--------|------|---------|--------------|
| Directory | Directory.pa.yaml | Searchable list of all employees; header with title, search box, and theme toggle; stat badges; click a row to open a profile | ModernTextInput (search), Toggle (dark/light), Gallery (employee cards), nested Gallery (skill chips), Avatar, Badge |
| Profile | Profile.pa.yaml | Selected employee's details — large avatar + contact info, skills as badges, recent-activity feed | Avatar, ModernText, Badge (skills via nested Gallery), Gallery (activity feed), Button (back), Toggle (dark/light) |

## Aesthetic Direction
Bold & high-contrast, near-black/near-white canvas with a single vivid electric-violet accent and a teal secondary accent. Card-based layout with drop shadows and intentional radius. Strong type hierarchy. Desktop, data-dense, AutoLayout (responsive).

**Runtime dark/light theme.** Every color property resolves through `If(gblDark, <dark>, <light>)` so both screens stay in sync. `gblDark` is a global boolean initialized to `true` in `App.OnStart` and flipped by a `Toggle` in each screen header.

- Primary background (canvas): `If(gblDark, RGBA(13,14,20,1), RGBA(248,248,250,1))`
- Surface / cards: `If(gblDark, RGBA(24,25,34,1), RGBA(255,255,255,1))`
- Text primary: `If(gblDark, RGBA(245,245,250,1), RGBA(15,16,24,1))`
- Text secondary / muted: `If(gblDark, RGBA(150,152,170,1), RGBA(110,112,128,1))`
- Accent (both modes): electric violet `RGBA(124,77,255,1)`
- Secondary accent (both modes): teal `RGBA(0,224,158,1)`
- Card border subtle (both modes): `RGBA(255,255,255,0.06)` in dark; use `RGBA(15,16,24,0.08)` in light — i.e. `If(gblDark, RGBA(255,255,255,0.06), RGBA(15,16,24,0.08))`

- Layout strategy: **AutoLayout** throughout (responsive desktop). Root container per screen is a Vertical AutoLayout `GroupContainer` filling `Parent.Height` / `Parent.Width`. Inner rows use Horizontal AutoLayout.
- Typography scale: Headers 28–32 Bold; section labels 13–14 Semibold (often uppercase, letter-spaced via muted color); body 14–16 Normal; captions 12 muted.

## Named Variables and Shared State
These names MUST be used verbatim and identically across both screens.

| Name | Type | Set where | Read where | Purpose |
|------|------|-----------|-----------|---------|
| `gblDark` | Boolean | `App.OnStart` (init `true`); flipped by header `Toggle.OnCheck`/`OnUncheck` on each screen | Every color property on both screens | Runtime dark/light theme flag |
| `gblSelectedEmployee` | Record (shape of colEmployees) | Directory: on employee card select; `App.OnStart` seeds it to `First(colEmployees)` | Profile screen `OnVisible` and all field bindings | Currently-viewed employee |
| `colEmployees` | Collection | `App.OnStart` | Directory gallery `Items`; Profile field source | Employee records |
| `colActivity` | Collection | `App.OnStart` | Profile activity Gallery `Items` (filtered by `gblSelectedEmployee.Id`) | Recent-activity feed |

**Theme toggle wiring (both screens, identical):** the header `Toggle` must reflect and drive `gblDark`:
- `Checked: =gblDark`
- `OnCheck: =Set(gblDark, true)`
- `OnUncheck: =Set(gblDark, false)`
- `Label: ="Dark mode"` (LabelPosition `Before`)

**Skills rendering:** `Skills` is a `Table({Skill: Text})`. Render chips with a nested horizontal-wrap Gallery (or a horizontal AutoLayout Gallery) whose `Items` is the skills table and whose template contains one `Badge` with `Content: =ThisItem.Skill`. Do NOT try to split a comma string — the data is already a table.

## Control Definitions

### Avatar
```
Control Avatar
Family: FluentV9

Input Properties (22):
  - AccessibleLabel: Text
  - Appearance: Enum
      Enum name: Avatar.Appearance
      Enum values: Brand, Colorful, Neutral
  - Badge: Enum
      Enum name: Avatar.Badge
      Enum values: Available, Away, Blocked, Busy, DoNotDisturb, None, Offline, OutOfOffice, Unknown
  - BasePaletteColor: Color
  - ContentLanguage: Text
  - DisplayMode: Enum
      Enum name: DisplayMode
      Enum values: Disabled, Edit, View
  - Font: Enum
      Enum name: Font
      Enum values: Arial, Courier New, Dancing Script, Georgia, Great Vibes, Lato, Lato Black, Lato Hairline, Lato Light, Open Sans, Open Sans Condensed, Patrick Hand, Segoe UI, Verdana
  - FontColor: Color
  - FontItalic: Boolean
  - FontSize: Number
  - FontStrikethrough: Boolean
  - FontUnderline: Boolean
  - FontWeight: Enum
      Enum name: FontWeight
      Enum values: Bold, Lighter, Normal, Semibold
  - Height: Number
  - Image: Record
  - Name: Text
  - OutOfOffice: Boolean
  - Shape: Enum
      Enum name: Avatar.Shape
      Enum values: Circular, Square
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional input properties if a child of a Vertical or Horizontal GroupContainer:
  - LayoutMinWidth: Number
  - LayoutMaxWidth: Number
  - LayoutMinHeight: Number
  - LayoutMaxHeight: Number
  - FillPortions: Number
  - AlignInContainer: Enum (SetByContainer, Start, Center, End, Stretch)

Additional input properties if a child of a Grid GroupContainer:
  - LayoutGridColumnStart: Number
  - LayoutGridColumnEnd: Number
  - LayoutGridRowStart: Number
  - LayoutGridRowEnd: Number

Output Properties (13):
  - AccessibleLabel: Text
  - Badge: Enum
  - ContentLanguage: Text
  - DisplayMode: Enum
  - Height: Number
  - Image: Record
  - Name: Text
  - OutOfOffice: Boolean
  - Shape: Enum
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number
```
**Usage notes:** The `Avatar` renders initials automatically from the `Name` property when no `Image` is supplied. Set `Name: =ThisItem.Name` (Directory rows) or `Name: =gblSelectedEmployee.Name` (Profile). Do NOT pass `Initials` to a `Text`/`Content` property — Avatar has no such property; it derives initials from `Name`. Use `Appearance: =Avatar.Appearance.Colorful` for variety or `Brand` to tie to the violet accent. Use `Shape: =Avatar.Shape.Circular`. Size via `Width`/`Height`.

### Badge
```
Control Badge
Family: FluentV9

Input Properties (22):
  - AccessibleLabel: Text
  - Align: Enum
      Enum name: Align
      Enum values: Center, Justify, Left, Right
  - Appearance: Enum
      Enum name: BadgeCanvas.Appearance
      Enum values: Filled, Ghost, Outline, Tint
  - BasePaletteColor: Color
  - Content: Text
  - ContentLanguage: Text
  - DisplayMode: Enum
      Enum name: DisplayMode
      Enum values: Disabled, Edit, View
  - Font: Enum
      Enum name: Font
      Enum values: Arial, Courier New, Dancing Script, Georgia, Great Vibes, Lato, Lato Black, Lato Hairline, Lato Light, Open Sans, Open Sans Condensed, Patrick Hand, Segoe UI, Verdana
  - FontColor: Color
  - FontItalic: Boolean
  - FontSize: Number
  - FontStrikethrough: Boolean
  - FontUnderline: Boolean
  - FontWeight: Enum
      Enum name: FontWeight
      Enum values: Bold, Lighter, Normal, Semibold
  - Height: Number
  - Shape: Enum
      Enum name: BadgeCanvas.Shape
      Enum values: Circular, Rounded, Square
  - ThemeColor: Enum
      Enum name: BadgeCanvas.ThemeColor
      Enum values: Brand, Danger, Important, Informative, Severe, Subtle, Success, Warning
  - VerticalAlign: Enum
      Enum name: VerticalAlign
      Enum values: Bottom, Middle, Top
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional input properties if a child of a Vertical or Horizontal GroupContainer:
  - LayoutMinWidth: Number
  - LayoutMaxWidth: Number
  - LayoutMinHeight: Number
  - LayoutMaxHeight: Number
  - FillPortions: Number
  - AlignInContainer: Enum (SetByContainer, Start, Center, End, Stretch)

Additional input properties if a child of a Grid GroupContainer:
  - LayoutGridColumnStart: Number
  - LayoutGridColumnEnd: Number
  - LayoutGridRowStart: Number
  - LayoutGridRowEnd: Number

Output Properties (10):
  - AccessibleLabel: Text
  - Content: Text
  - ContentLanguage: Text
  - DisplayMode: Enum
  - Height: Number
  - Shape: Enum
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number
```
**Usage notes:** Badge text goes in `Content` (not `Text`). For skill chips use `Content: =ThisItem.Skill`, `Appearance: =BadgeCanvas.Appearance.Tint`, `Shape: =BadgeCanvas.Shape.Rounded`. For semantic colors use the `ThemeColor` enum (e.g. `Brand`, `Informative`). To match the exact violet/teal palette instead of the theme set, use `Appearance.Filled` or `.Tint` with `BasePaletteColor` set to the accent RGBA. Department badge on Directory rows: `Content: =ThisItem.Department`.

### ModernTextInput
```
Control ModernTextInput
Family: React

Input Properties (38):
  - AccessibleLabel: Text
  - Align: Enum
      Enum name: Align
      Enum values: Center, Justify, Left, Right
  - Appearance: Enum
      Enum name: Appearance
      Enum values: FilledDarker, FilledLighter, Outline
  - BasePaletteColor: Color
  - BorderColor: Color
  - BorderStyle: Enum
      Enum name: BorderStyle
      Enum values: Dashed, Dotted, None, Solid
  - BorderThickness: Number
  - Color: Color
  - ContentLanguage: Text
  - Default: Text
  - DisplayMode: Enum
      Enum name: DisplayMode
      Enum values: Disabled, Edit, View
  - Fill: Color
  - Font: Enum
      Enum name: Font
      Enum values: Arial, Courier New, Dancing Script, Georgia, Great Vibes, Lato, Lato Black, Lato Hairline, Lato Light, Open Sans, Open Sans Condensed, Patrick Hand, Segoe UI, Verdana
  - FontWeight: Enum
      Enum name: FontWeight
      Enum values: Bold, Lighter, Normal, Semibold
  - Height: Number
  - Italic: Boolean
  - MaxLength: Number
  - OnChange: Boolean
  - PaddingBottom: Number
  - PaddingLeft: Number
  - PaddingRight: Number
  - PaddingTop: Number
  - Placeholder: Text
  - RadiusBottomLeft: Number
  - RadiusBottomRight: Number
  - RadiusTopLeft: Number
  - RadiusTopRight: Number
  - Required: Boolean
  - Size: Number
  - Strikethrough: Boolean
  - TriggerOutput: Enum
      Enum name: TriggerOutput
      Enum values: Delayed, FocusOut, Keypress
  - Type: Enum
      Enum name: TextInputType
      Enum values: Multiline, Password, Search, SingleLine
  - Underline: Boolean
  - ValidationState: Enum
      Enum name: ValidationState
      Enum values: Error, None
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional input properties if a child of a Vertical or Horizontal GroupContainer:
  - LayoutMinWidth: Number
  - LayoutMaxWidth: Number
  - LayoutMinHeight: Number
  - LayoutMaxHeight: Number
  - FillPortions: Number
  - AlignInContainer: Enum (SetByContainer, Start, Center, End, Stretch)

Additional input properties if a child of a Grid GroupContainer:
  - LayoutGridColumnStart: Number
  - LayoutGridColumnEnd: Number
  - LayoutGridRowStart: Number
  - LayoutGridRowEnd: Number

Output Properties (37):
  - AccessibleLabel: Text
  - Align: Enum
  - Appearance: Enum
  - BasePaletteColor: Color
  - BorderColor: Color
  - BorderStyle: Enum
  - BorderThickness: Number
  - Color: Color
  - ContentLanguage: Text
  - DisplayMode: Enum
  - Fill: Color
  - Font: Enum
  - FontWeight: Enum
  - Height: Number
  - Italic: Boolean
  - MaxLength: Number
  - PaddingBottom: Number
  - PaddingLeft: Number
  - PaddingRight: Number
  - PaddingTop: Number
  - Placeholder: Text
  - RadiusBottomLeft: Number
  - RadiusBottomRight: Number
  - RadiusTopLeft: Number
  - RadiusTopRight: Number
  - Required: Boolean
  - Size: Number
  - Strikethrough: Boolean
  - Text: Text
  - TriggerOutput: Enum
  - Type: Enum
  - Underline: Boolean
  - ValidationState: Enum
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number
```
**Usage notes:** The current text value is read from the **output** property `.Text` (e.g. `txtDirSearch.Text`), NOT `.Value`. Use `Placeholder` for hint text, `Type: =TextInputType.Search` for the search box. Set `TriggerOutput: =TriggerOutput.Keypress` for live search-as-you-type filtering. Theme it with `Fill` (surface color), `Color` (text color), `BorderColor`. There is no `HintText` property — use `Placeholder`.

### Toggle
```
Control Toggle
Family: FluentV9

Input Properties (23):
  - AccessibleLabel: Text
  - BasePaletteColor: Color
  - Checked: Boolean
  - ContentLanguage: Text
  - DisplayMode: Enum
      Enum name: DisplayMode
      Enum values: Disabled, Edit, View
  - Font: Enum
      Enum name: Font
      Enum values: Arial, Courier New, Dancing Script, Georgia, Great Vibes, Lato, Lato Black, Lato Hairline, Lato Light, Open Sans, Open Sans Condensed, Patrick Hand, Segoe UI, Verdana
  - FontColor: Color
  - FontItalic: Boolean
  - FontSize: Number
  - FontStrikethrough: Boolean
  - FontUnderline: Boolean
  - FontWeight: Enum
      Enum name: FontWeight
      Enum values: Bold, Lighter, Normal, Semibold
  - Height: Number
  - Label: Text
  - LabelPosition: Enum
      Enum name: Toggle.LabelPosition
      Enum values: Above, After, Before
  - OnCheck: Boolean
  - OnSelect: Boolean
  - OnUncheck: Boolean
  - ToggleSize: Number
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional input properties if a child of a Vertical or Horizontal GroupContainer:
  - LayoutMinWidth: Number
  - LayoutMaxWidth: Number
  - LayoutMinHeight: Number
  - LayoutMaxHeight: Number
  - FillPortions: Number
  - AlignInContainer: Enum (SetByContainer, Start, Center, End, Stretch)

Additional input properties if a child of a Grid GroupContainer:
  - LayoutGridColumnStart: Number
  - LayoutGridColumnEnd: Number
  - LayoutGridRowStart: Number
  - LayoutGridRowEnd: Number

Output Properties (8):
  - Checked: Boolean
  - ContentLanguage: Text
  - DisplayMode: Enum
  - Height: Number
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number
```
**Usage notes:** Drive theme state from `OnCheck`/`OnUncheck` and reflect current state with `Checked: =gblDark`. Wiring is identical on both screens (see Named Variables section). `Label: ="Dark mode"`, `LabelPosition: =Toggle.LabelPosition.Before`. Color the label with `FontColor` so it follows the theme.

> **Template-covered controls** (`GroupContainer`, `ModernText`, `Button`, `Gallery`) are used in standard ways. `ModernText` text goes in `Text`; size via `Size`; color via `FontColor`; weight via `FontWeight` enum; set `AutoHeight: =true` for wrapping/one-line labels. `Button` text goes in `Text`, click handler in `OnSelect`, color via `BasePaletteColor`/`Fill`. `Gallery` uses `Items`, `TemplateSize`, `OnSelect`, and `ThisItem` inside the template. `GroupContainer` AutoLayout uses `LayoutDirection`, `LayoutAlignItems`, `LayoutJustifyContent`, `LayoutGap`, `Padding*`, and `LayoutOverflowY`. `GroupContainer` has NO `OnSelect` — for the clickable employee row, put the click handler on the row `Gallery`'s `OnSelect` (set `gblSelectedEmployee` + `Navigate`).

## Per-Screen Specifications

### Directory
- **File:** Directory.pa.yaml
- **Purpose:** Searchable, scrollable list of all employees. Header with app title, search box, and dark/light Toggle. A row of summary stat badges (total employees, departments, etc.). A Gallery of employee cards — each shows Avatar (initials from Name), name, title, department badge, and skill chips. Selecting a card sets `gblSelectedEmployee` and navigates to Profile.
- **Archetype:** freeform
- **Layout:** Vertical AutoLayout root `GroupContainer` (`conDirRoot`) filling `Parent.Width` x `Parent.Height`, `Fill: =If(gblDark, RGBA(13,14,20,1), RGBA(248,248,250,1))`, `LayoutOverflowY: =LayoutOverflow.Scroll`, generous `PaddingLeft/Right` (~48), `LayoutGap` ~24. Sections top-to-bottom:
  1. **Header row** — Horizontal AutoLayout, `LayoutJustifyContent: =LayoutJustifyContent.SpaceBetween`, `LayoutAlignItems: =LayoutAlignItems.Center`. Left: `ModernText` title `="Employee Directory"` (Size 30, Bold, primary text color). Right: a small horizontal AutoLayout holding the search `ModernTextInput` and the theme `Toggle`.
  2. **Stat badge row** — Horizontal AutoLayout, `LayoutGap` ~12. `Badge` controls (or ModernText pills): total people `=CountRows(colEmployees) & " people"`, departments `=CountRows(GroupBy(colEmployees, "Department", "grp")) & " departments"`, and a filtered-count badge `=CountRows(galDirEmployees.AllItems) & " shown"`. Use `Appearance.Tint`; tie color to violet/teal accents via `BasePaletteColor`.
  3. **Employee Gallery** (`galDirEmployees`) — vertical Gallery, `Items` per filter formula below, `TemplateSize` ~120, `OnSelect: =Set(gblSelectedEmployee, ThisItem); Navigate(Profile, ScreenTransition.Fade)`. Card template (a Horizontal AutoLayout container inside the template, themed surface fill, drop shadow, rounded corners): `Avatar` (Name `=ThisItem.Name`, Shape Circular, Appearance Colorful) + a vertical text block (name `ModernText` Size 18 Bold; title `ModernText` Size 14 muted; `Badge` department `Content: =ThisItem.Department`) + a nested horizontal Gallery of skill chips (`Items: =ThisItem.Skills`, each template a `Badge` with `Content: =ThisItem.Skill`, Appearance Tint, Rounded).
- **Key Controls:**
  - `txtDirSearch` — `ModernTextInput`, `Type: =TextInputType.Search`, `TriggerOutput: =TriggerOutput.Keypress`, `Placeholder: ="Search name, title, department…"`. Themed Fill/Color/BorderColor via `If(gblDark, …)`.
  - `tglDirTheme` — `Toggle`, theme wiring from Named Variables section.
  - Stat `Badge` controls.
  - `galDirEmployees` — employee card Gallery (clickable rows).
  - nested skill-chip Gallery + `Badge` per skill.
- **Data Binding:**
  - Gallery `Items`:
    ```
    =Filter(
      colEmployees,
      IsBlank(txtDirSearch.Text)
      || !IsBlank(Find(Lower(txtDirSearch.Text), Lower(Name)))
      || !IsBlank(Find(Lower(txtDirSearch.Text), Lower(Title)))
      || !IsBlank(Find(Lower(txtDirSearch.Text), Lower(Department)))
    )
    ```
  - Skill chips inner Gallery `Items: =ThisItem.Skills`.
- **Navigation:** On card select → `Navigate(Profile, ScreenTransition.Fade)` (after setting `gblSelectedEmployee`). This is the only outbound navigation.
- **State:** No screen-local `OnVisible` state required (globals seeded in App.OnStart). Optionally `OnVisible` may re-assert nothing. All theming reads `gblDark`.

### Profile
- **File:** Profile.pa.yaml
- **Purpose:** Detailed view of `gblSelectedEmployee` — large Avatar + name/title/department, contact info (email, phone, location), skills as Badge chips, and a recent-activity feed filtered to this employee. Back button returns to Directory. Includes the same dark/light Toggle in its header.
- **Archetype:** freeform
- **Layout:** Vertical AutoLayout root `GroupContainer` (`conProRoot`) filling the screen, themed background, `LayoutOverflowY: =LayoutOverflow.Scroll`, `PaddingLeft/Right` ~48, `LayoutGap` ~24. Sections:
  1. **Header row** — Horizontal AutoLayout, SpaceBetween. Left: `Button` back (`btnProBack`, `Text: ="← Back"`, transparent-ish, `OnSelect: =Back()` or `Navigate(Directory, ScreenTransition.Fade)`). Right: theme `Toggle` (`tglProTheme`).
  2. **Identity card** — Horizontal AutoLayout surface card (themed fill, drop shadow, radius): large `Avatar` (`Name: =gblSelectedEmployee.Name`, Width/Height ~96, Circular, Appearance Brand/Colorful) + vertical text block: name `ModernText` Size 30 Bold; title `ModernText` Size 16 muted; department `Badge` (`Content: =gblSelectedEmployee.Department`).
  3. **Contact row** — Horizontal (or vertical) AutoLayout of three labeled `ModernText` facts: Email `=gblSelectedEmployee.Email`, Phone `=gblSelectedEmployee.Phone`, Location `=gblSelectedEmployee.Location`, each with a small uppercase muted caption label above the value.
  4. **Skills section** — uppercase muted `ModernText` header `="SKILLS"`, then a horizontal-wrap Gallery of `Badge` chips, `Items: =gblSelectedEmployee.Skills`, each `Content: =ThisItem.Skill`, Appearance Tint, Rounded, accent-tinted.
  5. **Recent activity section** — uppercase muted `ModernText` header `="RECENT ACTIVITY"`, then `galProActivity` Gallery, `Items` per filter below, `TemplateSize` ~84. Each row: `Action` `ModernText` Size 16 Bold; `Detail` `ModernText` Size 14 muted; `When` `ModernText` Size 12 muted right-aligned `=Text(ThisItem.When, "mmm d, hh:mm")`. A small accent left-edge `Rectangle` per row adds the bold accent detail.
- **Key Controls:**
  - `btnProBack` — `Button`, back navigation.
  - `tglProTheme` — `Toggle`, identical theme wiring.
  - `avtProMain` — large `Avatar`.
  - identity/contact `ModernText` labels + `Badge`.
  - skills `Badge` chips Gallery.
  - `galProActivity` — activity feed Gallery.
- **Data Binding:**
  - Skills Gallery `Items: =gblSelectedEmployee.Skills`.
  - Activity Gallery `Items: =Sort(Filter(colActivity, EmployeeId = gblSelectedEmployee.Id), When, SortOrder.Descending)`.
  - All identity/contact fields read `gblSelectedEmployee.*`.
- **Navigation:** Back → `Navigate(Directory, ScreenTransition.Fade)` (or `Back()`). No other outbound navigation.
- **State:** `OnVisible` — no required state beyond globals. Guard for safety: `gblSelectedEmployee` is always seeded in App.OnStart, so direct field access is safe; optionally wrap text values in `Coalesce(gblSelectedEmployee.Field, "—")`.

## TechnicalGuide Key Conventions
Screen builders MUST follow these:

- **Formula prefix:** every property value is a Power Fx formula and starts with `=`.
- **Multi-line formulas:** use the `|-` block scalar; put `=` on the first content line, not on the `|-` line.
- **Strings containing `: `** (colon + space) must be wrapped in quotes so YAML does not parse them as a mapping.
- **Power Fx record/table literals inline** (e.g. `{Skill: "x"}`) must be wrapped in a quoted YAML string when written inline in a property, e.g. `Default: "={Value: ""x""}"`. (Not needed here since literals live in App.OnStart, but applies if any inline record is added.)
- **Enum escaping:** enum values with spaces/special chars or leading digits need `'`-escaping (e.g. `='ButtonCanvas.Appearance'.Transparent`). The enums used here (`Avatar.Appearance`, `Avatar.Shape`, `BadgeCanvas.Appearance`, `BadgeCanvas.ThemeColor`, `BadgeCanvas.Shape`, `Toggle.LabelPosition`, `TextInputType`, `TriggerOutput`, `LayoutDirection`, `LayoutAlignItems`, `LayoutJustifyContent`, `LayoutOverflow`, `ScreenTransition`, `FontWeight`) are plain — no escaping needed.
- **AutoLayout rules:** do NOT mix ManualLayout inside AutoLayout. Every fixed-size child of an AutoLayout container must set `FillPortions: =0`. Use `LayoutOverflowY: =LayoutOverflow.Scroll` for the scrollable root. Dynamic gallery height when nested inside AutoLayout: `Height: =CountRows(Self.AllItems) * Self.TemplateHeight`.
- **GroupContainer has no OnSelect** — clickable employee rows use the Gallery's `OnSelect`. For any other clickable card region, overlay a transparent `Button`/`Rectangle`.
- **ModernText labels:** set `AutoHeight: =true` so they size to content.
- **Reading input values:** `ModernTextInput` current value is `<name>.Text` (output property), never `.Value`.
- **Avatar initials:** derived from `Name`; there is no text/content/initials input property — set `Name`.
- **Badge text:** goes in `Content`, not `Text`.
- **All colors theme-aware:** never hardcode a single RGBA for theme-dependent surfaces/text — wrap in `If(gblDark, <dark>, <light>)` using the exact values in the Aesthetic Direction section. The accent violet `RGBA(124,77,255,1)` and teal `RGBA(0,224,158,1)` are constant in both modes.
