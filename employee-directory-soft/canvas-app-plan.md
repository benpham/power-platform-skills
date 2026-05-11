# Canvas App Plan

## App Requirements

Employee Directory app for office staff. Target users: office staff on desktop. Aesthetic: Soft & Approachable (pastel tones, rounded corners, friendly feel). Features: browse and search employee profiles, contact info, and org structure.

## Working Directory

/Users/benpham/Projects/CanvasPluginTest/power-platform-skills/employee-directory-soft

## Discovery Summary

- Controls available: 121 — notable: GroupContainer, Gallery, Avatar, Badge, ModernText, Button, ModernTextInput, ModernCombobox, Rectangle, Toggle, ModernCard, Progress, ModernTabList
- Data sources: none connected
- Connectors: none connected

## Data Source Schemas

No data sources connected. App uses mock data via ClearCollect in App.OnStart.

### colEmployees (mock collection)

Fields populated in App.OnStart:

| Field | Type | Description |
|-------|------|-------------|
| Id | Number | Unique employee identifier |
| FullName | Text | Full display name |
| JobTitle | Text | Job title / role |
| Department | Text | One of: Engineering, Product, Design, People, Leadership |
| Email | Text | Work email address |
| Phone | Text | Work phone number |
| OfficeLocation | Text | City, Country |
| ManagerName | Text | Display name of direct manager |
| ManagerId | Number | Id of direct manager (0 if no manager) |

12 mock employees across 5 departments.

## API Details

No connectors connected.

## Screens

| Screen | File | Purpose | Key Controls |
|--------|------|---------|--------------|
| Directory | Directory.pa.yaml | Browse and search all employees with avatar gallery | Gallery, Avatar, ModernTextInput, ModernText, GroupContainer |
| Profile | Profile.pa.yaml | View full employee details — contact, department, manager | Avatar, ModernText, Button, GroupContainer |
| OrgChart | OrgChart.pa.yaml | Browse org structure filtered by department | Gallery, Avatar, ModernCombobox, ModernText, GroupContainer |
| Settings | Settings.pa.yaml | Dark/light mode toggle and app preferences | Toggle, ModernText, GroupContainer, Button |

## Aesthetic Direction

- Palette: Soft & Approachable — Lavender Pastel
- **Light palette** (default): background RGBA(247,245,252,1), surface RGBA(255,255,255,1), surfaceAlt RGBA(237,233,248,1), textPrimary RGBA(30,22,50,1), textSecondary RGBA(115,105,140,1), accent RGBA(130,100,210,1), onAccent RGBA(255,255,255,1)
- **Dark palette**: background RGBA(28,26,34,1), surface RGBA(40,37,48,1), surfaceAlt RGBA(52,48,62,1), textPrimary RGBA(240,238,245,1), textSecondary RGBA(170,165,185,1), accent RGBA(130,100,210,1), onAccent RGBA(255,255,255,1)
- Accent color: RGBA(130,100,210,1) — lavender-purple, same in both palettes
- Layout strategy: VerticalAutoLayout — app targets desktop but uses AutoLayout for responsiveness; conRoot wraps every screen
- Typography scale: headers 22–24px Bold, section titles 18px Semibold, body 15px Normal/Semibold, captions/labels 12–13px Normal
- Border radius: cards and inputs 12px, avatar 40px circular, badges 6px rounded
- Spacing: padding 16px standard, LayoutGap 12px between cards, 8px between related elements

## Named Variables and Shared State

### Theme Variables (required in every app)

All apps include a dark/light mode system. The following variables are initialised in `App.OnStart`. Use the FULL token set — all 11 fields are required.

```
Set(varDarkMode, false);
Set(varTheme,
  If(varDarkMode,
    {
      background:    RGBA(28, 26, 34, 1),
      surface:       RGBA(40, 37, 48, 1),
      surfaceAlt:    RGBA(52, 48, 62, 1),
      textPrimary:   RGBA(240, 238, 245, 1),
      textSecondary: RGBA(170, 165, 185, 1),
      accent:        RGBA(130, 100, 210, 1),
      onAccent:      RGBA(255, 255, 255, 1),
      border:        RGBA(255, 255, 255, 0.08),
      success:       RGBA(52, 199, 89, 1),
      error:         RGBA(255, 69, 58, 1),
      warning:       RGBA(255, 159, 10, 1)
    },
    {
      background:    RGBA(247, 245, 252, 1),
      surface:       RGBA(255, 255, 255, 1),
      surfaceAlt:    RGBA(237, 233, 248, 1),
      textPrimary:   RGBA(30, 22, 50, 1),
      textSecondary: RGBA(115, 105, 140, 1),
      accent:        RGBA(130, 100, 210, 1),
      onAccent:      RGBA(255, 255, 255, 1),
      border:        RGBA(0, 0, 0, 0.08),
      success:       RGBA(22, 163, 74, 1),
      error:         RGBA(220, 38, 38, 1),
      warning:       RGBA(217, 119, 6, 1)
    }
  )
);
```

`ToggleTheme()` is defined in `App.Formulas` (see App.pa.yaml). All dark-mode toggle buttons call `=ToggleTheme()` — never inline the full Set() chain.

Token reference (use EXACT field names — `textPrimary` not `text`):
- Screen `Fill` → `=varTheme.background`
- Container/card fill → `=varTheme.surface`
- Filter bar / alternate row fill → `=varTheme.surfaceAlt`
- Primary text `Color` → `=varTheme.textPrimary`
- Secondary/caption text `Color` → `=varTheme.textSecondary`
- Text ON accent backgrounds → `=varTheme.onAccent`
- Accent buttons, badges → `=varTheme.accent`
- Dividers, borders → `=varTheme.border`

### Other Shared State

| Variable | Type | Set In | Purpose |
|----------|------|--------|---------|
| `varDarkMode` | Boolean | App.OnStart | Tracks dark/light mode state |
| `varTheme` | Record | App.OnStart | Full color token set |
| `varSelectedEmployee` | Record | App.OnStart, Directory gallery OnSelect | Employee record currently being viewed in Profile screen |
| `varSearchText` | Text | App.OnStart, Directory search input | Current search query for filtering gallery |
| `varDeptFilter` | Text | App.OnStart, OrgChart combobox | Current department filter; "All" means no filter |
| `colEmployees` | Collection | App.OnStart | All 12 mock employee records |

## Control Definitions

### GroupContainer

```
Control GroupContainer
Family: Classic

Variants (3):
  - AutoLayout
  - GridLayout
  - ManualLayout

Input Properties (all variants, 20):
  - BorderColor: Color
  - BorderStyle: Enum
      Enum name: BorderStyle
      Enum values: Dashed, Dotted, None, Solid
  - BorderThickness: Number
  - ContentLanguage: Text
  - DropShadow: Enum
      Enum name: DropShadow
      Enum values: Bold, ExtraBold, Light, None, Regular, Semibold, Semilight
  - EnableChildFocus: Boolean
  - Fill: Color
  - Height: Number
  - PaddingBottom: Number
  - PaddingLeft: Number
  - PaddingRight: Number
  - PaddingTop: Number
  - RadiusBottomLeft: Number
  - RadiusBottomRight: Number
  - RadiusTopLeft: Number
  - RadiusTopRight: Number
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional input properties for Vertical or Horizontal AutoLayout:
  - LayoutAlignItems: Enum
      Enum name: LayoutAlignItems
      Enum values: Center, End, Start, Stretch
  - LayoutDirection: Enum
      Enum name: LayoutDirection
      Enum values: Horizontal, Vertical
  - LayoutGap: Number
  - LayoutJustifyContent: Enum
      Enum name: LayoutJustifyContent
      Enum values: Center, End, SpaceBetween, Start
  - LayoutOverflowX: Enum
      Enum name: LayoutOverflow
      Enum values: Hide, Scroll
  - LayoutOverflowY: Enum
      Enum name: LayoutOverflow
      Enum values: Hide, Scroll
  - LayoutWrap: Boolean

Additional input properties if a child of a Vertical or Horizontal GroupContainer:
  - LayoutMinWidth: Number
  - LayoutMaxWidth: Number
  - LayoutMinHeight: Number
  - LayoutMaxHeight: Number
  - FillPortions: Number
  - AlignInContainer: Enum (SetByContainer, Start, Center, End, Stretch)
```

### ModernText

```
Control ModernText
Family: React

Input Properties (32):
  - Align: Enum
      Enum name: Align
      Enum values: Center, Justify, Left, Right
  - AutoHeight: Boolean
  - BorderColor: Color
  - BorderStyle: Enum
  - BorderThickness: Number
  - Color: Color
  - ContentLanguage: Text
  - DisplayMode: Enum
  - Fill: Color
  - Font: Enum
  - FontWeight: Enum
      Enum name: FontWeight
      Enum values: Bold, Lighter, Normal, Semibold
  - Height: Number
  - Italic: Boolean
  - OnSelect: Boolean
  - PaddingBottom: Number
  - PaddingLeft: Number
  - PaddingRight: Number
  - PaddingTop: Number
  - RadiusBottomLeft: Number
  - RadiusBottomRight: Number
  - RadiusTopLeft: Number
  - RadiusTopRight: Number
  - Size: Number
  - Strikethrough: Boolean
  - Text: Text
  - Underline: Boolean
  - VerticalAlign: Enum
  - Visible: Boolean
  - Width: Number
  - Wrap: Boolean
  - X: Number
  - Y: Number

Additional input properties if a child of a Vertical or Horizontal GroupContainer:
  - FillPortions: Number
  - AlignInContainer: Enum (SetByContainer, Start, Center, End, Stretch)

NOTE: ModernText uses `Color` (not `FontColor`) for text color.
NOTE: ModernText uses `Size` (not `FontSize`) for font size.
NOTE: `Overflow` property does NOT exist on ModernText. Use `AutoHeight: =false` + `Wrap: =false` to truncate. Only nav title labels should use truncation.
```

### Button

```
Control Button
Family: FluentV9

Input Properties (38):
  - AcceptsFocus: Boolean
  - AccessibleLabel: Text
  - Align: Enum
  - Appearance: Enum
      Enum name: ButtonCanvas.Appearance
      Enum values: Outline, Primary, Secondary, Subtle, Transparent
  - BasePaletteColor: Color
  - BorderColor: Color
  - BorderRadius: Number
  - BorderRadiusBottomLeft: Number
  - BorderRadiusBottomRight: Number
  - BorderRadiusTopLeft: Number
  - BorderRadiusTopRight: Number
  - BorderStyle: Enum
  - BorderThickness: Number
  - ContentLanguage: Text
  - DisplayMode: Enum
  - Font: Enum
  - FontColor: Color
  - FontItalic: Boolean
  - FontSize: Number
  - FontStrikethrough: Boolean
  - FontUnderline: Boolean
  - FontWeight: Enum
  - Height: Number
  - Icon: Text          (Fluent icon name string, e.g. "Add", "Search", "Person")
  - IconRotation: Number
  - IconStyle: Enum
      Enum name: ButtonCanvas.IconStyle
      Enum values: Filled, Outline
  - Layout: Enum
      Enum name: ButtonCanvas.Layout
      Enum values: IconAfter, IconBefore, IconOnly, TextOnly
  - OnSelect: Boolean
  - PaddingBottom: Number
  - PaddingLeft: Number
  - PaddingRight: Number
  - PaddingTop: Number
  - Text: Text
  - VerticalAlign: Enum
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional input properties if a child of a Vertical or Horizontal GroupContainer:
  - FillPortions: Number
  - AlignInContainer: Enum

NOTE: Button uses `FontColor` (not `Color`) for text color.
NOTE: Button uses `FontSize` (not `Size`) for font size.
NOTE: Icon-only buttons must always have explicit Height AND Width (minimum 44px each).
```

### Gallery

```
Control Gallery
Family: Classic

Variants (2):
  - Vertical
  - Horizontal

Input Properties (27):
  - AccessibleLabel: Text
  - BorderColor: Color
  - BorderStyle: Enum
  - BorderThickness: Number
  - ContentLanguage: Text
  - Default: Record
  - DelayItemLoading: Boolean
  - DisplayMode: Enum
  - Fill: Color
  - FocusedBorderColor: Color
  - FocusedBorderThickness: Number
  - Height: Number
  - Items: Table
  - LoadingSpinner: Enum
  - LoadingSpinnerColor: Color
  - NavigationStep: Number
  - Selectable: Boolean
  - ShowNavigation: Boolean
  - ShowScrollbar: Boolean
  - TabIndex: Number
  - TemplatePadding: Number
  - TemplateSize: Number
  - Transition: Enum
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional input properties if a child of a Vertical or Horizontal GroupContainer:
  - FillPortions: Number
  - AlignInContainer: Enum

Output Properties (notable):
  - AllItems: Table
  - AllItemsCount: Number
  - Selected: Record
  - TemplateHeight: Number

NOTE: Gallery does NOT auto-stretch to parent width. Always set Width: =Parent.Width explicitly.
NOTE: Always set ShowScrollbar: =false to prevent phantom scrollbar indicators.
NOTE: Do NOT set LayoutOverflowY: Scroll on a container that holds a Gallery — gallery handles its own scrolling.
```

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
  - Font: Enum
  - FontColor: Color
  - FontItalic: Boolean
  - FontSize: Number
  - FontStrikethrough: Boolean
  - FontUnderline: Boolean
  - FontWeight: Enum
  - Height: Number
  - Image: Record
  - Name: Text          (used to generate colorful initials)
  - OutOfOffice: Boolean
  - Shape: Enum
      Enum name: Avatar.Shape
      Enum values: Circular, Square
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional input properties if a child of a Vertical or Horizontal GroupContainer:
  - FillPortions: Number
  - AlignInContainer: Enum

NOTE: Set Name to the employee's FullName to get auto-generated colorful initials.
NOTE: Use Appearance: ='Avatar.Appearance'.Colorful for the soft pastel style.
NOTE: Use Shape: ='Avatar.Shape'.Circular for the friendly rounded look.
```

### ModernTextInput

```
Control ModernTextInput
Family: React

Input Properties (39):
  - AccessibleLabel: Text
  - Align: Enum
  - Appearance: Enum
      Enum name: Appearance
      Enum values: FilledDarker, FilledLighter, Outline
  - BasePaletteColor: Color
  - BorderColor: Color
  - BorderStyle: Enum
  - BorderThickness: Number
  - Color: Color
  - ContentLanguage: Text
  - Default: Text
  - DisplayMode: Enum
  - Fill: Color
  - Font: Enum
  - FontWeight: Enum
  - Height: Number
  - Italic: Boolean
  - MaxLength: Number
  - OnChange: Boolean
  - OnSelect: Boolean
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
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional input properties if a child of a Vertical or Horizontal GroupContainer:
  - FillPortions: Number
  - AlignInContainer: Enum

Output Properties (notable):
  - Text: Text   (the current input value — use this in filter formulas)

NOTE: Use Type: =TextInputType.Search for the search bar.
NOTE: ModernTextInput uses Color (not FontColor) for text color.
NOTE: ModernTextInput uses Size (not FontSize) for font size.
```

### ModernCombobox

```
Control ModernCombobox
Family: React

Input Properties (41):
  - AccessibleLabel: Text
  - AllowExternalSelectedItems: Boolean
  - Appearance: Enum
      Enum name: Appearance
      Enum values: FilledDarker, FilledLighter, Outline
  - BasePaletteColor: Color
  - BorderColor: Color
  - BorderStyle: Enum
  - BorderThickness: Number
  - Color: Color
  - ContentLanguage: Text
  - DefaultSelectedItems: Table
  - DelayOutput: Boolean
  - DisplayMode: Enum
  - Fill: Color
  - Font: Enum
  - FontWeight: Enum
  - Height: Number
  - InputTextPlaceholder: Text
  - IsSearchable: Boolean
  - Italic: Boolean
  - ItemDisplayText: Text
  - Items: Table
  - MultiValueDelimiter: Text
  - OnChange: Boolean
  - PaddingBottom: Number
  - PaddingLeft: Number
  - PaddingRight: Number
  - PaddingTop: Number
  - RadiusBottomLeft: Number
  - RadiusBottomRight: Number
  - RadiusTopLeft: Number
  - RadiusTopRight: Number
  - Required: Boolean
  - SelectMultiple: Boolean
  - Size: Number
  - Strikethrough: Boolean
  - Underline: Boolean
  - ValidationState: Enum
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional input properties if a child of a Vertical or Horizontal GroupContainer:
  - FillPortions: Number
  - AlignInContainer: Enum

Output Properties (notable):
  - Selected: Record
  - SelectedItems: Table
  - SearchText: Text

CRITICAL: ModernCombobox does NOT reliably respect Height. Always wrap it in a GroupContainer with a fixed Height. Never set Height directly on ModernCombobox.
```

### Rectangle

```
Control Rectangle
Family: Classic

Input Properties (20):
  - AccessibleLabel: Text
  - BorderColor: Color
  - BorderStyle: Enum
  - BorderThickness: Number
  - ContentLanguage: Text
  - DisabledFill: Color
  - DisplayMode: Enum
  - Fill: Color
  - FocusedBorderColor: Color
  - FocusedBorderThickness: Number
  - Height: Number
  - HoverFill: Color
  - OnSelect: Boolean
  - PressedFill: Color
  - TabIndex: Number
  - Tooltip: Text
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional input properties if a child of a Vertical or Horizontal GroupContainer:
  - FillPortions: Number
  - AlignInContainer: Enum

NOTE: Used as a thin separator line between gallery rows. Set Fill: =varTheme.border, Height: =1.
```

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
  - Font: Enum
  - FontColor: Color
  - FontItalic: Boolean
  - FontSize: Number
  - FontStrikethrough: Boolean
  - FontUnderline: Boolean
  - FontWeight: Enum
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
  - FillPortions: Number
  - AlignInContainer: Enum

Output Properties:
  - Checked: Boolean

NOTE: Use Checked: =varDarkMode to bind to the dark mode variable.
NOTE: Use BasePaletteColor: =varTheme.accent to style the toggle with the app accent color.
NOTE: Set Label: ="" when the label is provided by a sibling ModernText in a conToggleRow component.
```

### Badge

```
Control Badge
Family: FluentV9

Input Properties (22):
  - AccessibleLabel: Text
  - Align: Enum
  - Appearance: Enum
      Enum name: BadgeCanvas.Appearance
      Enum values: Filled, Ghost, Outline, Tint
  - BasePaletteColor: Color
  - Content: Text
  - ContentLanguage: Text
  - DisplayMode: Enum
  - Font: Enum
  - FontColor: Color
  - FontItalic: Boolean
  - FontSize: Number
  - FontStrikethrough: Boolean
  - FontUnderline: Boolean
  - FontWeight: Enum
  - Height: Number
  - Shape: Enum
      Enum name: BadgeCanvas.Shape
      Enum values: Circular, Rounded, Square
  - ThemeColor: Enum
      Enum name: BadgeCanvas.ThemeColor
      Enum values: Brand, Danger, Important, Informative, Severe, Subtle, Success, Warning
  - VerticalAlign: Enum
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional input properties if a child of a Vertical or Horizontal GroupContainer:
  - FillPortions: Number
  - AlignInContainer: Enum

NOTE: Use Appearance: ='BadgeCanvas.Appearance'.Tint with ThemeColor: ='BadgeCanvas.ThemeColor'.Brand for department badges.
NOTE: Use Shape: ='BadgeCanvas.Shape'.Rounded for soft/friendly style.
```

---

## Shared Component YAML

Any component that appears on more than one screen is defined here as exact YAML. Screen builders copy verbatim, substituting only values called out in comments.

### Screen Root (conRoot)

Every screen starts with this exact root container. Never change Width, Height, LayoutAlignItems, or LayoutGap.

```yaml
# SCREEN ROOT — every screen starts with this
- conRoot:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Height: =Parent.Height
      Width: =Parent.Width
      LayoutDirection: =LayoutDirection.Vertical
      LayoutAlignItems: =LayoutAlignItems.Stretch
      LayoutGap: =0
    Children:
      # Top Nav Bar (FillPortions: =0, Height: =64)
      # Content area (FillPortions: =1)
      # Bottom Tab Bar (FillPortions: =0, Height: =64)
```

### Top Nav Bar

Used on every main screen (Directory, OrgChart, Settings). Copy verbatim; replace [SCREEN_TITLE] only.

```yaml
# TOP NAV BAR — copy verbatim; replace [SCREEN_TITLE] only
- conNavBar:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.surface
      Height: =64
      Width: =Parent.Width
      FillPortions: =0
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Horizontal
      LayoutAlignItems: =LayoutAlignItems.Center
      PaddingLeft: =16
      PaddingRight: =8
      DropShadow: =DropShadow.Regular
    Children:
      - txtNavTitle:
          Control: ModernText
          Properties:
            Text: ="[SCREEN_TITLE]"
            Size: =18
            FontWeight: =FontWeight.Semibold
            Color: =varTheme.textPrimary
            AutoHeight: =false
            Height: =32
            FillPortions: =1
            Wrap: =false
      - conNavActions:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =0
            BorderStyle: =BorderStyle.None
            LayoutDirection: =LayoutDirection.Horizontal
            LayoutAlignItems: =LayoutAlignItems.Center
            LayoutGap: =0
          Children:
            - btnNavDarkMode:
                Control: Button
                Properties:
                  Layout: ='ButtonCanvas.Layout'.IconOnly
                  Icon: =If(varDarkMode, "WeatherSunny", "Moon")
                  IconStyle: ='ButtonCanvas.IconStyle'.Outline
                  Appearance: ='ButtonCanvas.Appearance'.Transparent
                  FontColor: =varTheme.textSecondary
                  Height: =44
                  Width: =44
                  FillPortions: =0
                  OnSelect: =ToggleTheme()
            - btnNavSettings:
                Control: Button
                Properties:
                  Layout: ='ButtonCanvas.Layout'.IconOnly
                  Icon: ="Settings"
                  IconStyle: ='ButtonCanvas.IconStyle'.Outline
                  Appearance: ='ButtonCanvas.Appearance'.Transparent
                  FontColor: =varTheme.textSecondary
                  Height: =44
                  Width: =44
                  FillPortions: =0
                  OnSelect: =Navigate(Settings, ScreenTransition.Cover)
```

### Back Nav Bar

Used on the Profile screen (detail screen). Replace [BACK_TARGET] with `Directory` and [BACK_TRANSITION] with `ScreenTransition.UnCover`.

```yaml
# BACK NAV BAR — copy verbatim; replace [BACK_TARGET] and [BACK_TRANSITION]
- conBackNavBar:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.surface
      Height: =64
      Width: =Parent.Width
      FillPortions: =0
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Horizontal
      LayoutAlignItems: =LayoutAlignItems.Center
      PaddingLeft: =4
      PaddingRight: =8
      DropShadow: =DropShadow.Regular
    Children:
      - btnBackNav:
          Control: Button
          Properties:
            Layout: ='ButtonCanvas.Layout'.IconBefore
            Icon: ="ChevronLeft"
            IconStyle: ='ButtonCanvas.IconStyle'.Filled
            Appearance: ='ButtonCanvas.Appearance'.Transparent
            Text: ="Back"
            FontColor: =varTheme.accent
            Height: =44
            FillPortions: =0
            OnSelect: =Navigate([BACK_TARGET], [BACK_TRANSITION])
      - conBackNavTitle:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =1
            BorderStyle: =BorderStyle.None
            LayoutDirection: =LayoutDirection.Horizontal
            LayoutAlignItems: =LayoutAlignItems.Center
            LayoutJustifyContent: =LayoutJustifyContent.Center
          Children:
            - txtBackNavTitle:
                Control: ModernText
                Properties:
                  Text: ="Employee Profile"
                  Size: =18
                  FontWeight: =FontWeight.Semibold
                  Color: =varTheme.textPrimary
                  AutoHeight: =false
                  Height: =32
      - conBackNavSpacer:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =0
            Width: =52
            BorderStyle: =BorderStyle.None
            LayoutDirection: =LayoutDirection.Horizontal
```

### Bottom Tab Bar

Used on Directory, OrgChart, and Settings screens. The active tab for the current screen gets `FontColor: =varTheme.accent` and `IconStyle: ='ButtonCanvas.IconStyle'.Filled`; all others get `FontColor: =varTheme.textSecondary` and `IconStyle: ='ButtonCanvas.IconStyle'.Outline`. Tab order is always: Directory, OrgChart, Settings.

```yaml
# BOTTOM TAB BAR — copy verbatim to every main screen
# Change ONLY: FontColor and IconStyle for the active tab (see per-screen spec below)
- conBottomNav:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.surface
      Height: =64
      Width: =Parent.Width
      FillPortions: =0
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Horizontal
      LayoutAlignItems: =LayoutAlignItems.Center
      LayoutJustifyContent: =LayoutJustifyContent.SpaceEvenly
      PaddingLeft: =8
      PaddingRight: =8
      DropShadow: =DropShadow.Regular
    Children:
      - btnTabDirectory:
          Control: Button
          Properties:
            Text: ="Directory"
            Icon: ="People"
            Layout: ='ButtonCanvas.Layout'.IconAbove
            IconStyle: ='ButtonCanvas.IconStyle'.Filled     # ACTIVE on Directory; Outline on other screens
            Appearance: ='ButtonCanvas.Appearance'.Transparent
            FontColor: =varTheme.accent                    # ACTIVE on Directory; =varTheme.textSecondary on other screens
            FontSize: =12
            Height: =52
            FillPortions: =1
            OnSelect: =Navigate(Directory, ScreenTransition.Fade)
      - btnTabOrgChart:
          Control: Button
          Properties:
            Text: ="Org Chart"
            Icon: ="Organization"
            Layout: ='ButtonCanvas.Layout'.IconAbove
            IconStyle: ='ButtonCanvas.IconStyle'.Outline    # ACTIVE on OrgChart; Outline on other screens (Filled when active)
            Appearance: ='ButtonCanvas.Appearance'.Transparent
            FontColor: =varTheme.textSecondary              # ACTIVE on OrgChart: =varTheme.accent
            FontSize: =12
            Height: =52
            FillPortions: =1
            OnSelect: =Navigate(OrgChart, ScreenTransition.Fade)
      - btnTabSettings:
          Control: Button
          Properties:
            Text: ="Settings"
            Icon: ="Settings"
            Layout: ='ButtonCanvas.Layout'.IconAbove
            IconStyle: ='ButtonCanvas.IconStyle'.Outline    # ACTIVE on Settings: Filled
            Appearance: ='ButtonCanvas.Appearance'.Transparent
            FontColor: =varTheme.textSecondary              # ACTIVE on Settings: =varTheme.accent
            FontSize: =12
            Height: =52
            FillPortions: =1
            OnSelect: =Navigate(Settings, ScreenTransition.Fade)
```

### Gallery Row — With Avatar (Employee Row)

Used in Directory and OrgChart galleries. The parent Gallery must be configured first; row children go inside it.

**Parent Gallery configuration:**
```yaml
- galEmployees:
    Control: Gallery
    Variant: Vertical
    Properties:
      Items: =colFiltered          # replace with the filtered collection expression for each screen
      Width: =Parent.Width
      FillPortions: =1
      Visible: =CountRows(galEmployees.AllItems) > 0
      TemplateSize: =80
      TemplatePadding: =0
      ShowScrollbar: =false
      Fill: =RGBA(0,0,0,0)
      OnSelect: |-
        =Set(varSelectedEmployee, ThisItem);
        Navigate(Profile, ScreenTransition.Cover)
```

**Row template children (place inside the Gallery above):**
```yaml
- conRow:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.surface
      Height: =72
      LayoutDirection: =LayoutDirection.Horizontal
      LayoutAlignItems: =LayoutAlignItems.Center
      PaddingLeft: =16
      PaddingRight: =16
      LayoutGap: =12
    Children:
      - avRowPhoto:
          Control: Avatar
          Properties:
            Name: =ThisItem.FullName
            Appearance: ='Avatar.Appearance'.Colorful
            Shape: ='Avatar.Shape'.Circular
            Height: =40
            Width: =40
            FillPortions: =0
      - conRowText:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =1
            BorderStyle: =BorderStyle.None
            LayoutDirection: =LayoutDirection.Vertical
            LayoutJustifyContent: =LayoutJustifyContent.Center
            LayoutGap: =2
          Children:
            - lblRowPrimary:
                Control: ModernText
                Properties:
                  Text: =ThisItem.FullName
                  Size: =15
                  FontWeight: =FontWeight.Semibold
                  Color: =varTheme.textPrimary
                  AutoHeight: =false
                  Height: =22
            - lblRowSecondary:
                Control: ModernText
                Properties:
                  Text: =ThisItem.JobTitle & " · " & ThisItem.Department
                  Size: =13
                  Color: =varTheme.textSecondary
                  AutoHeight: =false
                  Height: =20
      - bdgRowDept:
          Control: Badge
          Properties:
            Content: =ThisItem.Department
            Appearance: ='BadgeCanvas.Appearance'.Tint
            ThemeColor: ='BadgeCanvas.ThemeColor'.Brand
            Shape: ='BadgeCanvas.Shape'.Rounded
            FillPortions: =0
- recRowSeparator:
    Control: Rectangle
    Properties:
      Fill: =varTheme.border
      Height: =1
      Width: =Parent.Width
      Y: =79
```

### Empty State

Used in Directory and OrgChart as the no-results state. The sibling gallery must have `Visible: =CountRows(galName.AllItems) > 0`. Replace [galName] with the actual gallery control name.

```yaml
- conEmptyState:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =RGBA(0,0,0,0)
      Visible: =CountRows([galName].AllItems) = 0
      FillPortions: =1
      LayoutDirection: =LayoutDirection.Vertical
      LayoutAlignItems: =LayoutAlignItems.Center
      LayoutJustifyContent: =LayoutJustifyContent.Center
      LayoutGap: =12
    Children:
      - btnEmptyIcon:
          Control: Button
          Properties:
            Layout: ='ButtonCanvas.Layout'.IconOnly
            Icon: ="PeopleSearch"
            Appearance: ='ButtonCanvas.Appearance'.Transparent
            FontColor: =varTheme.textSecondary
            Height: =56
            Width: =56
            FillPortions: =0
            DisplayMode: =DisplayMode.View
      - lblEmptyHeading:
          Control: ModernText
          Properties:
            Text: ="No employees found"
            Size: =16
            FontWeight: =FontWeight.Semibold
            Color: =varTheme.textPrimary
            AutoHeight: =true
      - lblEmptySubtext:
          Control: ModernText
          Properties:
            Text: ="Try adjusting your search or filter"
            Size: =13
            Color: =varTheme.textSecondary
            AutoHeight: =true
```

### Search Bar

Used in the Directory screen below the nav bar. Replace [VAR_SEARCH] with `varSearchText`.

```yaml
- conSearchBar:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.surface
      FillPortions: =0
      Width: =Parent.Width
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Horizontal
      LayoutAlignItems: =LayoutAlignItems.Center
      PaddingLeft: =16
      PaddingRight: =16
      PaddingTop: =8
      PaddingBottom: =8
    Children:
      - inpSearch:
          Control: ModernTextInput
          Properties:
            Type: =TextInputType.Search
            Placeholder: ="Search by name, title, or department…"
            FillPortions: =1
            Height: =44
            BasePaletteColor: =varTheme.accent
            Fill: =varTheme.surfaceAlt
            Color: =varTheme.textPrimary
            OnChange: =Set(varSearchText, inpSearch.Text)
```

### Section Header

Used above gallery sections. Replace the string inside Upper() with the section title.

```yaml
- txtSectionHeader:
    Control: ModernText
    Properties:
      Text: =Upper("[SECTION_TITLE]")
      Size: =12
      FontWeight: =FontWeight.Semibold
      Color: =varTheme.textSecondary
      AutoHeight: =true
      PaddingLeft: =16
      PaddingTop: =16
      PaddingBottom: =8
```

---

## Per-Screen Specifications

### Directory

- **File:** Directory.pa.yaml
- **Purpose:** Primary browse screen — shows all employees in a searchable, scrollable list with avatar, name, job title, and department badge.
- **Layout:** VerticalAutoLayout. conRoot → conNavBar (64px) → conSearchBar → txtSectionHeader → galEmployees (FillPortions: =1) + conEmptyState (FillPortions: =1, Visible toggled) → conBottomNav (64px).
- **Key Controls:**
  - Top Nav Bar: title = "Employee Directory"
  - Search Bar: binds to `varSearchText` via `inpSearch`
  - Section header: "PEOPLE" (using `=Upper("People")`)
  - Gallery (galEmployees): filtered by `varSearchText` — `Items: =Search(colEmployees, varSearchText, "FullName", "JobTitle", "Department")`. TemplateSize: =80. OnSelect: Set(varSelectedEmployee, ThisItem); Navigate(Profile, ScreenTransition.Cover)
  - Each row: Avatar (Colorful, Circular, 40px), FullName (Size 15 Semibold), JobTitle + Department (Size 13 textSecondary), Badge (Department, Tint, Brand, Rounded)
  - Empty State: visible when CountRows(galEmployees.AllItems) = 0; icon "PeopleSearch"
  - Bottom Tab Bar: Directory tab active (accent, Filled)
- **Shared Components:**
  - Top Nav Bar: title = "Employee Directory"; Settings button navigates to Settings
  - Bottom Tab Bar: `btnTabDirectory` active (FontColor: =varTheme.accent, IconStyle: Filled); others inactive
  - Gallery Row with Avatar (employee row pattern)
  - Search Bar
  - Empty State: [galName] = galEmployees
- **Data Binding:**
  - `Items: =Search(colEmployees, varSearchText, "FullName", "JobTitle", "Department")` on galEmployees
  - `OnChange: =Set(varSearchText, inpSearch.Text)` on inpSearch
  - `OnSelect: =Set(varSelectedEmployee, ThisItem); Navigate(Profile, ScreenTransition.Cover)` on gallery
- **Navigation:** Gallery row tap → Profile (Cover). Bottom nav → OrgChart (Fade), Settings (Fade).
- **State:** OnVisible: `=Set(varSearchText, "")`  to reset search on each visit.
- **Theme usage:** Screen Fill: =varTheme.background. All fills/colors via varTheme tokens.

---

### Profile

- **File:** Profile.pa.yaml
- **Purpose:** Full employee profile detail view — shows large avatar, name, title, contact info (email, phone, location), department, and manager card.
- **Layout:** VerticalAutoLayout. conRoot → conBackNavBar (64px) → conScrollContent (FillPortions: =1, LayoutOverflowY: Scroll) containing all profile content. No bottom tab bar on this screen (it is a detail screen).
- **Key Controls:**
  - Back Nav Bar: "Back" button (ChevronLeft) navigates to Directory (UnCover); title centered "Employee Profile"
  - Hero section inside conScrollContent: large Avatar (80px, Colorful, Circular), FullName (Size 24 Bold), JobTitle (Size 16 textSecondary)
  - Contact info section: section header "CONTACT", then info rows for Email, Phone, OfficeLocation
  - Details section: section header "DETAILS", then Department and Manager rows
  - Each info row: a ModernText label (Size 12 Semibold textSecondary) and a ModernText value (Size 15 textPrimary)
  - Manager row: small Avatar (32px) + manager name text, tappable (if ManagerId > 0, navigate to their profile)
- **Shared Components:**
  - Back Nav Bar: BACK_TARGET = Directory, BACK_TRANSITION = ScreenTransition.UnCover
  - Section Header: "CONTACT", "DETAILS"
- **Data Binding:**
  - All fields reference `varSelectedEmployee`: `varSelectedEmployee.FullName`, `varSelectedEmployee.JobTitle`, `varSelectedEmployee.Email`, `varSelectedEmployee.Phone`, `varSelectedEmployee.OfficeLocation`, `varSelectedEmployee.Department`, `varSelectedEmployee.ManagerName`
- **Navigation:** Back → Directory (UnCover). Manager name button → `Set(varSelectedEmployee, LookUp(colEmployees, Id = varSelectedEmployee.ManagerId)); Navigate(Profile, ScreenTransition.Cover)` (only shown if ManagerId > 0)
- **State:** No OnVisible state needed; varSelectedEmployee is set in the gallery's OnSelect before navigation.
- **Theme usage:** Screen Fill: =varTheme.background. conScrollContent Fill: =varTheme.background. Hero section has no DropShadow. Info card containers use varTheme.surface with RadiusTopLeft/Right/Bottom 12px. DropShadow: =DropShadow.Semilight on info cards.

**Detailed layout for conScrollContent children:**

```
conScrollContent (FillPortions: =1, LayoutOverflowY: Scroll, PaddingLeft: =16, PaddingRight: =16, PaddingTop: =24, PaddingBottom: =24, LayoutGap: =16)
  conHero          (surface, Radius 12, PaddingAll 24, LayoutDirection Vertical, LayoutAlignItems Center, LayoutGap 8)
    avProfilePhoto   (Avatar, 80x80, Colorful, Circular)
    txtProfileName   (ModernText, Size 24, Bold, textPrimary, AutoHeight true)
    txtProfileTitle  (ModernText, Size 16, Normal, textSecondary, AutoHeight true)
  txtContactHeader (Section header "CONTACT")
  conContactCard   (surface, Radius 12, PaddingAll 16, LayoutDirection Vertical, LayoutGap 12, DropShadow Semilight)
    conEmailRow    (Horizontal, LayoutAlignItems Center, LayoutGap 8)
      btnEmailIcon   (Button, IconOnly, "Person", Transparent, textSecondary, 32x32)
      conEmailText   (Vertical, FillPortions 1, LayoutGap 2)
        lblEmailLabel  (ModernText, Size 12, Semibold, textSecondary, "Email")
        lblEmailValue  (ModernText, Size 15, Normal, textPrimary, =varSelectedEmployee.Email)
    conPhoneRow    (same pattern as email row, icon "Calendar" — use "Person" as fallback, label "Phone", value =varSelectedEmployee.Phone)
    conLocationRow (same pattern, label "Office", value =varSelectedEmployee.OfficeLocation)
  txtDetailsHeader (Section header "DETAILS")
  conDetailsCard   (surface, Radius 12, PaddingAll 16, LayoutDirection Vertical, LayoutGap 12, DropShadow Semilight)
    conDeptRow     (Horizontal, LayoutAlignItems Center, LayoutGap 8)
      lblDeptLabel   (ModernText, Size 12, Semibold, textSecondary, "Department")
      bdgDept        (Badge, Content =varSelectedEmployee.Department, Tint, Brand, Rounded, FillPortions 0)
    conManagerRow  (Horizontal, LayoutAlignItems Center, LayoutGap 8, Visible =varSelectedEmployee.ManagerId > 0)
      lblMgrLabel    (ModernText, Size 12, Semibold, textSecondary, "Reports To", FillPortions 0, Width 80)
      avMgrPhoto     (Avatar, 32x32, Colorful, Circular, Name =varSelectedEmployee.ManagerName)
      lblMgrName     (ModernText, Size 15, Normal, accent color, =varSelectedEmployee.ManagerName, FillPortions 1)
      btnViewMgr     (Button, TextOnly, "View", Secondary, Height 32, Width 64, OnSelect: Set(varSelectedEmployee, LookUp(colEmployees, Id = varSelectedEmployee.ManagerId)); Navigate(Profile, ScreenTransition.Cover))
```

---

### OrgChart

- **File:** OrgChart.pa.yaml
- **Purpose:** Browse org structure filtered by department — shows employees grouped/filtered by department with a department combobox filter.
- **Layout:** VerticalAutoLayout. conRoot → conNavBar (64px) → conFilterRow (60px) → txtSectionHeader → galOrgEmployees (FillPortions: =1) + conEmptyState (FillPortions: =1, Visible toggled) → conBottomNav (64px).
- **Key Controls:**
  - Top Nav Bar: title = "Org Chart"
  - Filter row: ModernCombobox (wrapped in 44px container) with department options; binds to varDeptFilter
  - Section header: dynamic — `=Upper(If(varDeptFilter = "All", "All Employees", varDeptFilter))`
  - Gallery (galOrgEmployees): filtered by department — `Items: =If(varDeptFilter = "All", SortByColumns(colEmployees, "Department", SortOrder.Ascending), Filter(colEmployees, Department = varDeptFilter))`. TemplateSize: =80. OnSelect same as Directory gallery.
  - Each row: same Avatar row pattern as Directory
  - Empty State: icon "PeopleSearch"
  - Bottom Tab Bar: OrgChart tab active
- **Shared Components:**
  - Top Nav Bar: title = "Org Chart"
  - Bottom Tab Bar: `btnTabOrgChart` active (FontColor: =varTheme.accent, IconStyle: Filled); others inactive
  - Gallery Row with Avatar (employee row pattern — same as Directory)
  - Empty State: [galName] = galOrgEmployees
  - Section Header (dynamic text formula)
- **Data Binding:**
  - Combobox Items: `=Distinct(AddColumns(colEmployees, "Value", Department), Value)` — produces a table of unique department names for the combobox. Add a manual "All" option via `=Table({Value: "All"}) & Distinct(AddColumns(colEmployees, "Value", Department), Value)`.
  - `OnChange: =Set(varDeptFilter, If(IsBlank(cmbDeptFilter.Selected), "All", cmbDeptFilter.Selected.Value))` on the combobox
  - Gallery Items: `=If(varDeptFilter = "All", SortByColumns(colEmployees, "Department", SortOrder.Ascending), Filter(colEmployees, Department = varDeptFilter))`
  - Gallery OnSelect: `=Set(varSelectedEmployee, ThisItem); Navigate(Profile, ScreenTransition.Cover)`
- **Navigation:** Gallery row tap → Profile (Cover). Bottom nav → Directory (Fade), Settings (Fade).
- **State:** OnVisible: `=Set(varDeptFilter, "All")` to reset filter on each visit.
- **Theme usage:** Screen Fill: =varTheme.background. Filter row Fill: =varTheme.surfaceAlt.

**Filter row detail:**

```yaml
- conFilterRow:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.surfaceAlt
      FillPortions: =0
      Height: =60
      Width: =Parent.Width
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Horizontal
      LayoutAlignItems: =LayoutAlignItems.Center
      LayoutGap: =8
      PaddingLeft: =16
      PaddingRight: =16
    Children:
      - conDeptFilterWrapper:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =1
            Height: =44
            BorderStyle: =BorderStyle.None
            LayoutDirection: =LayoutDirection.Vertical
            LayoutAlignItems: =LayoutAlignItems.Stretch
          Children:
            - cmbDeptFilter:
                Control: ModernCombobox
                Properties:
                  Items: =Table({Value: "All"}, {Value: "Engineering"}, {Value: "Product"}, {Value: "Design"}, {Value: "People"}, {Value: "Leadership"})
                  ItemDisplayText: =ThisItem.Value
                  InputTextPlaceholder: ="Filter by department…"
                  FillPortions: =1
                  BasePaletteColor: =varTheme.accent
                  Fill: =varTheme.surface
                  Color: =varTheme.textPrimary
                  OnChange: =Set(varDeptFilter, If(IsBlank(cmbDeptFilter.Selected), "All", cmbDeptFilter.Selected.Value))
```

---

### Settings

- **File:** Settings.pa.yaml
- **Purpose:** App preference panel — exposes the dark/light mode toggle and displays app version info.
- **Layout:** VerticalAutoLayout. conRoot → conNavBar (64px) → conScrollContent (FillPortions: =1, LayoutOverflowY: Scroll) → conBottomNav (64px).
- **Key Controls:**
  - Top Nav Bar: title = "Settings"
  - Section header: "APPEARANCE"
  - Dark Mode toggle row (using Form Field — Toggle Row pattern): Label "Dark Mode", Description "Switch between light and dark theme", Toggle bound to varDarkMode
  - Section header: "ABOUT"
  - Info card with app name "Employee Directory" and version "v1.0"
  - Bottom Tab Bar: Settings tab active
- **Shared Components:**
  - Top Nav Bar: title = "Settings"; Settings nav button hidden/disabled (already on Settings screen) — set btnNavSettings `Visible: =false`
  - Bottom Tab Bar: `btnTabSettings` active (FontColor: =varTheme.accent, IconStyle: Filled); others inactive
  - Section Header: "APPEARANCE", "ABOUT"
- **Data Binding:**
  - Toggle `Checked: =varDarkMode`
  - Toggle `OnCheck: =ToggleTheme()`
  - Toggle `OnUncheck: =ToggleTheme()`
- **Navigation:** Bottom nav → Directory (Fade), OrgChart (Fade).
- **State:** No OnVisible state needed.
- **Theme usage:** Screen Fill: =varTheme.background.

**Detailed layout for conScrollContent children:**

```
conScrollContent (FillPortions: =1, LayoutOverflowY: Scroll, PaddingLeft: =16, PaddingRight: =16, PaddingTop: =16, PaddingBottom: =24, LayoutGap: =12, LayoutAlignItems: Stretch, Width: =Parent.Width)
  txtAppearanceHeader  (Section header "APPEARANCE")
  conDarkModeRow       (Toggle Row — varTheme.surface, Radius 12, PaddingAll 16, Horizontal, SpaceBetween, LayoutAlignItems Center)
    conDarkModeLabel     (Vertical, FillPortions 1, LayoutGap 4)
      txtDarkModeLabel     (ModernText, Size 16, Semibold, textPrimary, "Dark Mode")
      txtDarkModeDesc      (ModernText, Size 12, Normal, textSecondary, "Switch between light and dark theme")
    togDarkMode          (Toggle, Checked =varDarkMode, BasePaletteColor =varTheme.accent, Label ="", FillPortions 0, OnCheck =ToggleTheme(), OnUncheck =ToggleTheme())
  txtAboutHeader       (Section header "ABOUT")
  conAboutCard         (surface, Radius 12, PaddingAll 16, LayoutDirection Vertical, LayoutGap 8, DropShadow Semilight)
    txtAppName           (ModernText, Size 16, Semibold, textPrimary, "Employee Directory")
    txtAppVersion        (ModernText, Size 13, Normal, textSecondary, "Version 1.0 · Contoso Corp")
```

---

## TechnicalGuide Key Conventions

Screen builders must follow these YAML syntax rules exactly:

### Formula prefix

Every property value that is a formula must start with `=`:
```yaml
Text: =varSelectedEmployee.FullName
Fill: =varTheme.surface
Visible: =CountRows(galEmployees.AllItems) > 0
```

### Multi-line formulas — use `|-`

Any formula spanning multiple lines uses the `|-` block scalar. The `=` prefix goes on the FIRST content line:
```yaml
OnSelect: |-
  =Set(varSelectedEmployee, ThisItem);
  Navigate(Profile, ScreenTransition.Cover)
```

### String quoting

Strings containing `: ` must be quoted:
```yaml
# WRONG
HintText: =Label: enter a value
# RIGHT
HintText: ="Label: enter a value"
```

### Record literals must be quoted

Power Fx record literals `{Value: "x"}` look like YAML mappings — always wrap in quotes:
```yaml
# WRONG
Default: ={Value: "Tab1"}
# RIGHT
Default: '={Value: "Tab1"}'
```

### Enum escaping

Enum names containing dots or spaces require single-quote escaping:
```yaml
Appearance: ='ButtonCanvas.Appearance'.Transparent
Layout: ='ButtonCanvas.Layout'.IconOnly
IconStyle: ='ButtonCanvas.IconStyle'.Filled
Shape: ='Avatar.Shape'.Circular
Appearance: ='Avatar.Appearance'.Colorful
Appearance: ='BadgeCanvas.Appearance'.Tint
ThemeColor: ='BadgeCanvas.ThemeColor'.Brand
Shape: ='BadgeCanvas.Shape'.Rounded
```

### Color rule

Never hardcode colors. All colors reference `varTheme` tokens:
```yaml
# CORRECT
Fill: =varTheme.surface
Color: =varTheme.textPrimary
FontColor: =varTheme.accent
# WRONG
Fill: =RGBA(255,255,255,1)
Color: =Color.White
```
The only allowed hardcoded color: `=RGBA(0,0,0,0)` (fully transparent).

### ModernText vs Button color properties

- `ModernText` uses `Color` for text color and `Size` for font size
- `Button` uses `FontColor` for text color and `FontSize` for font size

### Gallery rules

Always set these three properties on every Gallery:
```yaml
Width: =Parent.Width          # gallery does NOT auto-stretch
ShowScrollbar: =false         # prevents phantom scrollbar indicators
FillPortions: =1              # fills remaining vertical space
```
Never put `LayoutOverflowY: =LayoutOverflow.Scroll` on a container that holds a Gallery — gallery scrolls itself.

### AutoLayout rules

- Root container: always `Height: =Parent.Height`, `Width: =Parent.Width`, `LayoutAlignItems: =LayoutAlignItems.Stretch`, `LayoutGap: =0`
- Fixed-height bars (nav, bottom): `FillPortions: =0`
- Scrollable content area: `FillPortions: =1`
- Every vertical GroupContainer must have `LayoutAlignItems: =LayoutAlignItems.Stretch` AND `Width: =Parent.Width` to prevent children collapsing to content width
- Horizontal filter rows: use `LayoutAlignItems: =LayoutAlignItems.Center` (NOT Stretch) with explicit `Height` on the row

### BorderStyle on containers

All GroupContainers that should appear borderless must explicitly set:
```yaml
BorderStyle: =BorderStyle.None
```
GroupContainers have a visible border by default.

### Nav bar structure

- Always `Width: =Parent.Width` on nav bars
- Never use `LayoutJustifyContent: SpaceBetween` with `FillPortions` on `ModernText` — use an invisible spacer or `FillPortions: =1` on the title text instead
- `DropShadow: =DropShadow.Regular` on nav bars and bottom bars only
- No DropShadow on content sections or hero areas

### Screen transitions

| Situation | Transition |
|-----------|-----------|
| Between top-level sections (nav tabs) | `ScreenTransition.Fade` |
| Going deeper (list → detail) | `ScreenTransition.Cover` |
| Going back | `ScreenTransition.UnCover` |
| Tapping the already-active nav tab | `ScreenTransition.None` (or Fade is acceptable) |

### Confirmed valid Fluent icon names (use ONLY these)

`Add`, `Dismiss`, `ChevronLeft`, `ChevronRight`, `ArrowLeft`, `Search`, `Settings`, `Home`, `History`, `CheckmarkCircle`, `Edit`, `Delete`, `Filter`, `MoreHorizontal`, `Person`, `Calendar`, `Warning`, `Info`, `InboxEmpty`, `WeatherSunny`, `Moon`, `People`, `Organization`, `PeopleSearch`

Invalid names (never use): `Dashboard`, `Board`, `WeatherMoon`, `Email`, `Phone`, `Location`, `Map`, `Team`
