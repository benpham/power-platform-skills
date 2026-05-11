# Canvas App Plan

## App Requirements

Build an RTO (Return-to-Office) Badge Tracker app for Microsoft employees. The app lets users log when they badge into the office, tracks their weekly in-office days against a 3-day-per-week target, shows a running streak, and provides a history view with search and filter. A Settings screen exposes the dark/light mode toggle and user profile info.

## Working Directory

/Users/benpham/Projects/CanvasPluginTest/power-platform-skills/rto-badge-tracker

## Discovery Summary

- Controls available: FluentV9 family — GroupContainer (AutoLayout), ModernText, Button (ButtonCanvas), Toggle, Gallery (Vertical), Badge (BadgeCanvas), Progress, Avatar, ModernTextInput, ModernTabList
- Data sources: none connected — app uses in-memory collections (mock data seeded in App.OnStart)
- Connectors: none connected

## Data Source Schemas

No external data sources are used. All data is held in app-level collections initialised in `App.OnStart`:

### colLocations
| Field | Type |
|---|---|
| LocationId | Number |
| Name | Text |

Seed rows: Redmond - Building 4, Redmond - Building 17, Bellevue - Lincoln Square, Seattle - Westlake, Issaquah - Campus

### colBadgeIns
| Field | Type |
|---|---|
| RecordId | Number |
| Employee | Text |
| BadgeDate | Date |
| Location | Text |
| Status | Text ("Confirmed" \| "Pending") |

Ten seed rows spanning 2026-04-08 → 2026-04-21 for employee "Alex Chen".

## API Details

No connectors are used in this app.

## Screens

| Screen | File | Purpose | Key Controls |
|--------|------|---------|--------------|
| Dashboard | Dashboard.pa.yaml | Home screen — weekly count hero, stats strip, badge-in CTA, bottom nav | GroupContainer, ModernText, Progress, Avatar, Button, Badge |
| BadgeIn | BadgeIn.pa.yaml | Select office location and confirm badge-in for today | GroupContainer, ModernText, Gallery, Badge, Button |
| History | History.pa.yaml | Searchable, filterable log of all badge-in records | GroupContainer, ModernText, ModernTextInput, ModernTabList, Gallery, Badge |
| Settings | Settings.pa.yaml | User profile card + dark/light mode toggle + about section | GroupContainer, ModernText, Avatar, Toggle, Button |

## Aesthetic Direction

- Palette: dark-default, professional and minimal with a vibrant teal accent
- **Dark palette** (default): background RGBA(18,18,18,1), surface RGBA(30,30,30,1), textPrimary RGBA(240,240,240,1), textSecondary RGBA(160,160,160,1), accent RGBA(0,200,177,1)
- **Light palette**: background RGBA(245,245,245,1), surface RGBA(255,255,255,1), textPrimary RGBA(18,18,18,1), textSecondary RGBA(100,100,100,1), accent RGBA(0,200,177,1)
- Accent color: RGBA(0,200,177,1) — teal, same in both palettes
- Layout strategy: VerticalAutoLayout — all screens use a top-level `GroupContainer` with `Variant: AutoLayout` and `LayoutDirection: Vertical`. Mobile-first, no fixed pixel positioning.
- Typography scale: hero count 48pt Bold, screen title 18pt Semibold, section heading 14–16pt Semibold, body 13–15pt Regular, caption/label 11–12pt Regular

## Named Variables and Shared State

### Theme Variables (required in every screen)

All apps include a dark/light mode system. The following variables are initialised in `App.OnStart`:

```
// Default to dark mode
Set(varDarkMode, true);
Set(varTheme,
  If(varDarkMode,
    {
      background:    RGBA(18,  18,  18,  1),
      surface:       RGBA(30,  30,  30,  1),
      textPrimary:   RGBA(240, 240, 240, 1),
      textSecondary: RGBA(160, 160, 160, 1),
      accent:        RGBA(0,   200, 177, 1)
    },
    {
      background:    RGBA(245, 245, 245, 1),
      surface:       RGBA(255, 255, 255, 1),
      textPrimary:   RGBA(18,  18,  18,  1),
      textSecondary: RGBA(100, 100, 100, 1),
      accent:        RGBA(0,   200, 177, 1)
    }
  )
);
```

The toggle in the nav bar (and the Toggle control in the Settings screen) runs:

```
Set(varDarkMode, !varDarkMode);
Set(varTheme,
  If(varDarkMode,
    {background: RGBA(18,18,18,1), surface: RGBA(30,30,30,1), textPrimary: RGBA(240,240,240,1), textSecondary: RGBA(160,160,160,1), accent: RGBA(0,200,177,1)},
    {background: RGBA(245,245,245,1), surface: RGBA(255,255,255,1), textPrimary: RGBA(18,18,18,1), textSecondary: RGBA(100,100,100,1), accent: RGBA(0,200,177,1)}
  )
);
```

Every screen and container references `varTheme` for all color properties:
- Screen `Fill` → `=varTheme.background`
- Card / container fill → `=varTheme.surface`
- Primary label `Color` → `=varTheme.textPrimary`
- Secondary label `Color` → `=varTheme.textSecondary`
- Accent elements (buttons, badges, highlights) → `=varTheme.accent`

### Other Shared State

| Variable | Type | Set in | Purpose |
|---|---|---|---|
| varDarkMode | Boolean | App.OnStart, dark-mode toggle | Drives varTheme selection |
| varTheme | Record | App.OnStart, dark-mode toggle | All Fill / FontColor / Color properties |
| varTargetDays | Number | App.OnStart | RTO weekly target (3) |
| varCurrentWeekCount | Number | App.OnStart, BadgeIn confirm | Count of badge-ins in current Mon–Fri week |
| varStreak | Number | App.OnStart | Consecutive confirmed office days (mock: 2) |
| varSelectedLocation | Text | App.OnStart, BadgeIn.OnVisible, Gallery.OnSelect | Currently selected office for badge-in |
| varHistoryFilter | Text | App.OnStart, History.OnVisible, ModernTabList.OnChange | Active filter tab ("All" / "Confirmed" / "Pending") |
| varSearchText | Text | App.OnStart, History.OnVisible, ModernTextInput.OnChange | Search string for history list |
| colLocations | Collection | App.OnStart | Office location lookup list |
| colBadgeIns | Collection | App.OnStart, BadgeIn confirm | All badge-in records |

## Control Definitions

### GroupContainer (AutoLayout)

Used as the primary layout primitive on every screen. Key properties:

| Property | Notes |
|---|---|
| Variant | `AutoLayout` — enables responsive flex-box layout |
| LayoutDirection | `=LayoutDirection.Vertical` or `=LayoutDirection.Horizontal` |
| LayoutGap | Gap in pixels between children |
| LayoutAlignItems | `=LayoutAlignItems.Center`, `=LayoutAlignItems.Stretch`, etc. |
| LayoutJustifyContent | `=LayoutJustifyContent.SpaceBetween`, `=LayoutJustifyContent.Center`, etc. |
| FillPortions | Fractional width/height within parent AutoLayout container |
| PaddingTop / PaddingBottom / PaddingLeft / PaddingRight | Inner padding |
| RadiusTopLeft / RadiusTopRight / RadiusBottomLeft / RadiusBottomRight | Corner radius |
| Fill | Background color formula |
| DropShadow | `=DropShadow.Semilight` for card elevation |
| Width / Height | Explicit size when FillPortions is not used |

### ModernText

| Property | Notes |
|---|---|
| Text | Formula string |
| Size | Font size in pt |
| FontWeight | `=FontWeight.Bold`, `=FontWeight.Semibold`, `=FontWeight.Normal` |
| Color | FontColor formula (references `varTheme.textPrimary` etc.) |
| AutoHeight | `=true` — text wraps and grows vertically |

### Button (ButtonCanvas)

| Property | Notes |
|---|---|
| Text | Label string formula |
| Appearance | `='ButtonCanvas.Appearance'.Primary`, `.Transparent`, `.Outline` |
| Layout | `='ButtonCanvas.Layout'.IconOnly`, `.IconBefore`, `.TextOnly` |
| Icon | Fluent icon name string (e.g., `="Home"`, `="Settings"`, `="CheckmarkCircle"`) |
| IconStyle | `='ButtonCanvas.IconStyle'.Filled`, `.Outline` |
| BasePaletteColor | Accent color for Primary buttons |
| FontColor | Text / icon color |
| FontWeight | `=FontWeight.Semibold` |
| FontSize | Font size in pt |
| Height / Width | Explicit dimensions |
| OnSelect | Formula executed on tap |

### Toggle

| Property | Notes |
|---|---|
| Checked | Boolean formula (`=varDarkMode`) |
| BasePaletteColor | Accent color when checked |
| FontColor | Label color |
| Label | Label text (`=""` to hide) |
| LabelPosition | `='Toggle.LabelPosition'.Before` or `.After` |
| ToggleSize | Size in pt |
| OnCheck | Formula when toggled on |
| OnUncheck | Formula when toggled off |

### Gallery (Vertical)

| Property | Notes |
|---|---|
| Variant | `Vertical` |
| Items | Data source, collection, or inline table formula |
| TemplateSize | Height of each row in pixels |
| TemplatePadding | Padding around each row |
| Fill | Gallery background |
| ShowScrollbar | `=false` to hide scrollbar |
| FillPortions | Take remaining vertical space in AutoLayout parent |
| OnSelect | Formula on row tap (use `ThisItem` to access row fields) |
| Children | Template controls placed inside each row |

### Badge (BadgeCanvas)

| Property | Notes |
|---|---|
| Content | Display text formula |
| Appearance | `='BadgeCanvas.Appearance'.Filled`, `.Outline`, `.Ghost` |
| Shape | `='BadgeCanvas.Shape'.Rounded`, `.Circular`, `.Square` |
| ThemeColor | `='BadgeCanvas.ThemeColor'.Success`, `.Warning`, `.Informative`, `.Danger` |
| FontSize | Font size in pt |
| Visible | Boolean formula for conditional visibility |

### Progress

| Property | Notes |
|---|---|
| Value | Current progress value formula |
| Max | Maximum value |
| BasePaletteColor | Accent fill color |
| Shape | `='Progress.Shape'.Rounded` |
| Thickness | `='Progress.Thickness'.Large` |
| Width | Explicit width (typically `=Parent.Width - 40`) |
| Height | Bar height in pixels |

### Avatar

| Property | Notes |
|---|---|
| Name | Display name used to generate initials |
| Appearance | `='Avatar.Appearance'.Brand` |
| Shape | `='Avatar.Shape'.Circular` |
| BasePaletteColor | Background accent color |
| Height / Width | Explicit size |

### ModernTextInput

| Property | Notes |
|---|---|
| Type | `=TextInputType.Search`, `.Text`, `.Password`, etc. |
| Placeholder | Hint text formula |
| Fill | Input background color |
| Color | Text color |
| BasePaletteColor | Accent / focus ring color |
| FillPortions | `=1` to fill parent width |
| OnChange | Formula executed when value changes (use `Self.Text`) |

### ModernTabList

| Property | Notes |
|---|---|
| Items | Inline array or collection of tab values, e.g. `=["All","Confirmed","Pending"]` |
| Default | Selected tab record — must use quoted YAML: `'={Value: "All"}'` |
| BasePaletteColor | Accent color for selected tab |
| Color | Tab label color |
| Width | Explicit or `=Parent.Width` |
| PaddingLeft | Left offset |
| FillPortions | `=0` to prevent growing |
| OnChange | Formula on tab switch (use `Self.Selected.Value`) |

## Per-Screen Specifications

### Dashboard

- **File:** Dashboard.pa.yaml
- **Purpose:** Home screen showing weekly in-office count, progress bar, streak + total stats, and a prominent "Badge In Today" CTA. Bottom tab bar for app navigation.
- **Layout:** VerticalAutoLayout. Root `conDashboardRoot` (Vertical, fills screen). Children: nav bar → hero card → stats row → CTA strip → bottom nav.
- **Key Controls:**
  - `conNavBar` — surface-colored top bar with app title and dark-mode / settings icon buttons
  - `conHero` — surface card with rounded bottom corners; contains week count (48pt Bold accent), user Avatar, Progress bar, and progress label
  - `conStatsRow` — horizontal row of three equal stat cards (streak, total check-ins, weekly target)
  - `btnBadgeInToday` — full-width Primary button navigating to BadgeIn
  - `conBottomNav` — surface-colored bottom bar with Home / History / Badge In nav buttons
- **Data Binding:** `varCurrentWeekCount`, `varTargetDays`, `varStreak`, `CountRows(colBadgeIns)`
- **Navigation:** Settings (settings icon), BadgeIn (CTA button + bottom nav), History (bottom nav)
- **State:** No OnVisible; all state set at App level.
- **Theme usage:** Screen Fill `=varTheme.background`; surfaces `=varTheme.surface`; all text via `varTheme.textPrimary` / `varTheme.textSecondary`; accent via `varTheme.accent`. Nav bar dark-mode toggle (top-right) on every screen.

### BadgeIn

- **File:** BadgeIn.pa.yaml
- **Purpose:** Select an office location from a tappable gallery and confirm today's badge-in. Writes to `colBadgeIns` and recalculates `varCurrentWeekCount`.
- **Layout:** VerticalAutoLayout. Root `conBadgeInRoot` (Vertical, fills screen). Children: nav bar → date display card → location gallery (flex-grows) → confirm button section → bottom nav.
- **Key Controls:**
  - `conBiNavBar` — surface nav bar with "Badge In" title and dark-mode toggle
  - `conDateDisplay` — surface card showing today's formatted date
  - `galLocations` — Vertical Gallery bound to `colLocations`; each row is a rounded container highlighted in accent when selected; shows a "Selected" Badge badge on the active row
  - `btnConfirmBadgeIn` — full-width Primary button; collects new record to `colBadgeIns`, recalculates week count, navigates to Dashboard
  - `conBiBottomNav` — bottom nav bar
- **Data Binding:** `colLocations` (gallery), `varSelectedLocation` (selection state), `colBadgeIns` (write on confirm), `varCurrentWeekCount` (recalculated after confirm)
- **Navigation:** Dashboard (back after confirm), History (bottom nav)
- **State:** `OnVisible: Set(varSelectedLocation, "Redmond - Building 4")` — resets selection on each visit.
- **Theme usage:** Same pattern as Dashboard. Accent highlight on selected location row: `Fill: =If(varSelectedLocation = ThisItem.Name, varTheme.accent, varTheme.surface)`.

### History

- **File:** History.pa.yaml
- **Purpose:** Searchable, filterable log of all badge-in records. Users can search by location or date, and filter by status tab.
- **Layout:** VerticalAutoLayout. Root `conHistoryRoot` (Vertical, fills screen). Children: nav bar (FillPortions 0) → search bar (FillPortions 0) → tab list (FillPortions 0) → gallery (FillPortions 1) → bottom nav (FillPortions 0).
- **Key Controls:**
  - `conHisNavBar` — nav bar with "Badge History" title and dark-mode toggle
  - `inpSearch` — `ModernTextInput` (Type: Search) bound to `varSearchText`
  - `tabHistoryFilter` — `ModernTabList` with items `["All","Confirmed","Pending"]`; `Default: '={Value: "All"}'`; `OnChange: Set(varHistoryFilter, Self.Selected.Value)`
  - `galBadgeIns` — Vertical Gallery filtered by `varHistoryFilter` and `varSearchText`; each row shows date, location, and a colored `Badge` for status
  - `conHisBottomNav` — bottom nav bar
- **Data Binding:** `colBadgeIns` (gallery source), `varHistoryFilter` (tab filter), `varSearchText` (search filter)
- **Navigation:** Dashboard (bottom nav), BadgeIn (bottom nav)
- **State:** `OnVisible: Set(varSearchText, ""); Set(varHistoryFilter, "All")` — clears search and resets filter tab on each visit.
- **Theme usage:** Standard varTheme pattern. Badge ThemeColor: `=If(ThisItem.Status = "Confirmed", 'BadgeCanvas.ThemeColor'.Success, 'BadgeCanvas.ThemeColor'.Warning)`.

### Settings

- **File:** Settings.pa.yaml
- **Purpose:** User preference panel. Shows user profile card (Avatar + name/email), dark/light mode Toggle in a card row, and an About section with app version.
- **Layout:** VerticalAutoLayout. Root `conSettingsRoot` (Vertical, fills screen). Children: nav bar → user card → preferences section → about section.
- **Key Controls:**
  - `conStgNavBar` — nav bar with Back button (`Back()`), "Settings" title, and dark-mode toggle
  - `conUserCard` — surface card with Avatar ("Alex Chen") and user name/email labels
  - `conDarkModeRow` — surface card row with "Dark Mode" label + description, and `Toggle` control bound to `varDarkMode`; `OnCheck` sets dark theme, `OnUncheck` sets light theme
  - `conAboutRow` — surface card row showing app name and version
- **Data Binding:** `varDarkMode` (Toggle.Checked), `varTheme` (all colors)
- **Navigation:** `Back()` on back button
- **State:** No OnVisible state; `varDarkMode` and `varTheme` already set at App level.
- **Theme usage:** Standard varTheme pattern. Toggle `Checked: =varDarkMode`, `BasePaletteColor: =varTheme.accent`.

## TechnicalGuide Key Conventions

### Formula prefix — `=` required

Every property value that is a Power Fx formula must begin with `=`:

```yaml
Text: ="Hello"
Fill: =varTheme.background
Size: =14
```

### Multi-line formulas — `|-` block scalar

Any formula spanning multiple lines uses `|-`. The `=` prefix goes on the **first content line**:

```yaml
OnSelect: |-
  =Set(varDarkMode, !varDarkMode);
  Set(varTheme,
    If(varDarkMode,
      {background: RGBA(18,18,18,1), ...},
      {background: RGBA(245,245,245,1), ...}
    )
  )
```

### YAML quoting — record literals must be quoted

Power Fx record literals (`{Key: "value"}`) contain `: ` which YAML parses as a mapping key. Always wrap in single quotes:

```yaml
Default: '={Value: "All"}'
```

### Enum escaping — single-quoted namespace access

FluentV9 enum namespaces that contain dots require single-quote escaping in Power Fx:

```yaml
Appearance: ='ButtonCanvas.Appearance'.Primary
ThemeColor: ='BadgeCanvas.ThemeColor'.Success
Shape: ='Avatar.Shape'.Circular
```

### AutoLayout containers — key patterns

- Root screen container: `Width: =Parent.Width`, `Height: =Parent.Height`, `LayoutGap: =0`
- Nav bars: `Height: =56`, `FillPortions: =0` (or omit for explicit height)
- Flex-growing sections: `FillPortions: =1` (takes remaining space)
- Fixed sections (nav bar, button strip): `FillPortions: =0` or explicit Height

### Gallery template children

Gallery row children are written as `Children:` inside the Gallery block, not as siblings. The gallery owns the template; controls inside reference `ThisItem.<Field>`.

### varTheme field names

This app uses `textPrimary` and `textSecondary` (not `text`). Every `Color:` and `FontColor:` must reference `varTheme.textPrimary` or `varTheme.textSecondary` accordingly.
