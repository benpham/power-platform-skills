# Canvas App Plan

## App Requirements

A grocery list app where users can create and manage different grocery lists. Each list is composed of items that can be checked off.

User preferences:
- Target users & device: Office staff on desktop
- Aesthetic direction: Bold & High-Contrast
- Features: Create lists, manage multiple lists, add items to lists, check off items

## Working Directory

/Users/benpham/Projects/CanvasPluginTest/power-platform-skills/grocery-list

## Discovery Summary

- Controls available: 121 — notable: GroupContainer, Gallery, ModernText, Button, ModernTextInput, Badge, Toggle, Rectangle, Avatar, Badge, Progress, ModernCard
- Data sources: none connected
- Connectors: none connected

All data is managed in local Power Fx collections seeded in `App.OnStart`.

## Data Source Schemas

No data sources connected. All data uses collections:

### colLists

Records: `{ID: Number, Name: Text, ItemCount: Number, CheckedCount: Number}`

- `ID` — unique integer identifier for the list
- `Name` — display name of the grocery list
- `ItemCount` — total number of items in the list
- `CheckedCount` — number of checked-off items

### colItems

Records: `{ID: Number, ListID: Number, Name: Text, IsChecked: Boolean}`

- `ID` — unique integer identifier for the item
- `ListID` — foreign key to `colLists.ID`
- `Name` — item name
- `IsChecked` — whether the item has been checked off

## API Details

No connectors used.

## Screens

| Screen | File | Purpose | Key Controls |
|--------|------|---------|--------------|
| Lists | Lists.pa.yaml | Main screen — browse all grocery lists; select a list to open its items | Gallery, ModernText, Button, Badge |
| Items | Items.pa.yaml | View and manage items in the selected list; check off items; add new items inline | Gallery, Button, ModernText, ModernTextInput, Rectangle |
| AddList | AddList.pa.yaml | Create a new grocery list — enter a name and confirm | ModernTextInput, Button, GroupContainer |
| Settings | Settings.pa.yaml | App preferences — dark/light mode toggle | Toggle, ModernText, GroupContainer |

## Aesthetic Direction

**Theme:** Bold & High-Contrast editorial. Near-black charcoal background, bright white text, vivid lime-green accent. Large bold typography for list names, accent-colored checkmarks, strong item-count badges.

**Dark palette** (default): background RGBA(12,12,14,1), surface RGBA(24,24,28,1), surfaceAlt RGBA(36,36,42,1), textPrimary RGBA(250,250,250,1), textSecondary RGBA(160,160,168,1), accent RGBA(180,255,80,1), onAccent RGBA(10,30,0,1)

**Light palette**: background RGBA(245,245,247,1), surface RGBA(255,255,255,1), surfaceAlt RGBA(235,235,240,1), textPrimary RGBA(12,12,14,1), textSecondary RGBA(100,100,110,1), accent RGBA(100,200,0,1), onAccent RGBA(255,255,255,1)

**Accent color:** RGBA(180,255,80,1) dark / RGBA(100,200,0,1) light

**Layout strategy:** VerticalAutoLayout throughout. Desktop target — no bottom tab bar. Navigation between Lists and Items via gallery row selection. AddList and Settings accessed via top nav bar buttons.

**Typography scale:**
- Screen headline: Size=32, FontWeight=Bold
- List name in gallery: Size=18, FontWeight=Semibold
- Item name in gallery: Size=16, FontWeight=Normal
- Caption / secondary: Size=13, FontWeight=Normal
- Nav bar title: Size=18, FontWeight=Semibold

**Spacing:** 4px grid. PaddingLeft/Right on containers = 16px. LayoutGap between cards = 12–16px. PaddingTop/Bottom inside cards = 16px.

**Border radius:** Cards = 12px. Inputs = 8px. Badges = pill (100px effective via Rounded shape).

## Named Variables and Shared State

### Theme Variables (required in every app)

All apps include a dark/light mode system. The following variables are initialised in `App.OnStart`. Use the FULL token set — all 11 fields are required.

```
Set(varDarkMode, false);
Set(varTheme,
  If(varDarkMode,
    {
      background:    RGBA(12,12,14,1),
      surface:       RGBA(24,24,28,1),
      surfaceAlt:    RGBA(36,36,42,1),
      textPrimary:   RGBA(250,250,250,1),
      textSecondary: RGBA(160,160,168,1),
      accent:        RGBA(180,255,80,1),
      onAccent:      RGBA(10,30,0,1),
      border:        RGBA(255,255,255,0.08),
      success:       RGBA(52,199,89,1),
      error:         RGBA(255,69,58,1),
      warning:       RGBA(255,159,10,1)
    },
    {
      background:    RGBA(245,245,247,1),
      surface:       RGBA(255,255,255,1),
      surfaceAlt:    RGBA(235,235,240,1),
      textPrimary:   RGBA(12,12,14,1),
      textSecondary: RGBA(100,100,110,1),
      accent:        RGBA(100,200,0,1),
      onAccent:      RGBA(255,255,255,1),
      border:        RGBA(0,0,0,0.08),
      success:       RGBA(22,163,74,1),
      error:         RGBA(220,38,38,1),
      warning:       RGBA(217,119,6,1)
    }
  )
);
```

Define `ToggleTheme()` as a User Defined Function in `App.Formulas`:
```
ToggleTheme(): Void = (
  Set(varDarkMode, !varDarkMode);
  Set(varTheme,
    If(varDarkMode,
      { background: RGBA(12,12,14,1), surface: RGBA(24,24,28,1), surfaceAlt: RGBA(36,36,42,1), textPrimary: RGBA(250,250,250,1), textSecondary: RGBA(160,160,168,1), accent: RGBA(180,255,80,1), onAccent: RGBA(10,30,0,1), border: RGBA(255,255,255,0.08), success: RGBA(52,199,89,1), error: RGBA(255,69,58,1), warning: RGBA(255,159,10,1) },
      { background: RGBA(245,245,247,1), surface: RGBA(255,255,255,1), surfaceAlt: RGBA(235,235,240,1), textPrimary: RGBA(12,12,14,1), textSecondary: RGBA(100,100,110,1), accent: RGBA(100,200,0,1), onAccent: RGBA(255,255,255,1), border: RGBA(0,0,0,0.08), success: RGBA(22,163,74,1), error: RGBA(220,38,38,1), warning: RGBA(217,119,6,1) }
    )
  )
)
```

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
| `varSelectedList` | Record (colLists row) | App.OnStart, Lists screen OnSelect | The currently open grocery list |
| `varNextItemID` | Number | App.OnStart | Auto-increment ID for new items |
| `varNextListID` | Number | App.OnStart | Auto-increment ID for new lists |
| `varNewItemName` | Text | Items.OnVisible | Bound to the inline new-item input |
| `varNewListName` | Text | AddList.OnVisible | Bound to the list name input |

Collections:
- `colLists` — all grocery lists `{ID: Number, Name: Text, ItemCount: Number, CheckedCount: Number}`
- `colItems` — all items across all lists `{ID: Number, ListID: Number, Name: Text, IsChecked: Boolean}`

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
  - BorderStyle: Enum (Dashed, Dotted, None, Solid)
  - BorderThickness: Number
  - ContentLanguage: Text
  - DropShadow: Enum (Bold, ExtraBold, Light, None, Regular, Semibold, Semilight)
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
  - LayoutAlignItems: Enum (Center, End, Start, Stretch)
  - LayoutDirection: Enum (Horizontal, Vertical)
  - LayoutGap: Number
  - LayoutJustifyContent: Enum (Center, End, SpaceBetween, Start)
  - LayoutOverflowX: Enum (Hide, Scroll)
  - LayoutOverflowY: Enum (Hide, Scroll)
  - LayoutWrap: Boolean

Additional input properties if a child of a Vertical or Horizontal GroupContainer:
  - LayoutMinWidth: Number
  - LayoutMaxWidth: Number
  - LayoutMinHeight: Number
  - LayoutMaxHeight: Number
  - FillPortions: Number
  - AlignInContainer: Enum (SetByContainer, Start, Center, End, Stretch)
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
  - BorderStyle: Enum (Dashed, Dotted, None, Solid)
  - BorderThickness: Number
  - ContentLanguage: Text
  - Default: Record
  - DelayItemLoading: Boolean
  - DisplayMode: Enum (Disabled, Edit, View)
  - Fill: Color
  - FocusedBorderColor: Color
  - FocusedBorderThickness: Number
  - Height: Number
  - Items: Table
  - LoadingSpinner: Enum (Controls, Data, None)
  - LoadingSpinnerColor: Color
  - NavigationStep: Number
  - Selectable: Boolean
  - ShowNavigation: Boolean
  - ShowScrollbar: Boolean
  - TabIndex: Number
  - TemplatePadding: Number
  - TemplateSize: Number
  - Transition: Enum (None, Pop, Push)
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional input properties if a child of a Vertical or Horizontal GroupContainer:
  - FillPortions: Number
  - AlignInContainer: Enum (SetByContainer, Start, Center, End, Stretch)

Output Properties (notable):
  - AllItems: Table
  - Selected: Record
  - TemplateHeight: Number
  - TemplateWidth: Number
```

### ModernText

```
Control ModernText
Family: React

Input Properties (32):
  - Align: Enum (Center, Justify, Left, Right)
  - AutoHeight: Boolean
  - BorderColor: Color
  - BorderStyle: Enum (Dashed, Dotted, None, Solid)
  - BorderThickness: Number
  - Color: Color
  - ContentLanguage: Text
  - DisplayMode: Enum (Disabled, Edit, View)
  - Fill: Color
  - Font: Enum (Arial, Segoe UI, Lato, Open Sans, Georgia, Verdana, ...)
  - FontWeight: Enum (Bold, Lighter, Normal, Semibold)
  - Height: Number
  - Italic: Boolean
  - OnSelect: Boolean
  - PaddingBottom: Number
  - PaddingLeft: Number
  - PaddingRight: Number
  - PaddingTop: Number
  - RadiusBottomLeft/TopLeft/TopRight/BottomRight: Number
  - Size: Number
  - Strikethrough: Boolean
  - Text: Text
  - Underline: Boolean
  - VerticalAlign: Enum (Bottom, Middle, Top)
  - Visible: Boolean
  - Width: Number
  - Wrap: Boolean
  - X: Number
  - Y: Number

Additional if child of AutoLayout GroupContainer:
  - FillPortions: Number
  - AlignInContainer: Enum
```

### Button

```
Control Button
Family: FluentV9

Input Properties (38):
  - AcceptsFocus: Boolean
  - AccessibleLabel: Text
  - Align: Enum (Center, Justify, Left, Right)
  - Appearance: Enum (ButtonCanvas.Appearance: Outline, Primary, Secondary, Subtle, Transparent)
  - BasePaletteColor: Color
  - BorderColor: Color
  - BorderRadius: Number
  - BorderRadiusBottomLeft/BottomRight/TopLeft/TopRight: Number
  - BorderStyle: Enum (Dashed, Dotted, None, Solid)
  - BorderThickness: Number
  - ContentLanguage: Text
  - DisplayMode: Enum (Disabled, Edit, View)
  - Font: Enum
  - FontColor: Color
  - FontItalic: Boolean
  - FontSize: Number
  - FontStrikethrough: Boolean
  - FontUnderline: Boolean
  - FontWeight: Enum (Bold, Lighter, Normal, Semibold)
  - Height: Number
  - Icon: Text
  - IconRotation: Number
  - IconStyle: Enum (ButtonCanvas.IconStyle: Filled, Outline)
  - Layout: Enum (ButtonCanvas.Layout: IconAfter, IconBefore, IconOnly, TextOnly)
  - OnSelect: Boolean
  - PaddingBottom/Top/Left/Right: Number
  - Text: Text
  - VerticalAlign: Enum (Bottom, Middle, Top)
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional if child of AutoLayout GroupContainer:
  - FillPortions: Number
  - AlignInContainer: Enum
```

### ModernTextInput

```
Control ModernTextInput
Family: React

Input Properties (39):
  - AccessibleLabel: Text
  - Align: Enum (Center, Justify, Left, Right)
  - Appearance: Enum (FilledDarker, FilledLighter, Outline)
  - BasePaletteColor: Color
  - BorderColor: Color
  - BorderStyle: Enum
  - BorderThickness: Number
  - Color: Color
  - ContentLanguage: Text
  - Default: Text
  - DisplayMode: Enum (Disabled, Edit, View)
  - Fill: Color
  - Font: Enum
  - FontWeight: Enum (Bold, Lighter, Normal, Semibold)
  - Height: Number
  - Italic: Boolean
  - MaxLength: Number
  - OnChange: Boolean
  - OnSelect: Boolean
  - PaddingBottom/Top/Left/Right: Number
  - Placeholder: Text
  - RadiusBottomLeft/BottomRight/TopLeft/TopRight: Number
  - Required: Boolean
  - Size: Number
  - Strikethrough: Boolean
  - TriggerOutput: Enum (Delayed, FocusOut, Keypress)
  - Type: Enum (TextInputType: Multiline, Password, Search, SingleLine)
  - Underline: Boolean
  - ValidationState: Enum (Error, None)
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Output Properties (notable):
  - Text: Text  (current input value)
```

### Rectangle

```
Control Rectangle
Family: Classic

Input Properties (20):
  - AccessibleLabel: Text
  - BorderColor: Color
  - BorderStyle: Enum (Dashed, Dotted, None, Solid)
  - BorderThickness: Number
  - ContentLanguage: Text
  - DisabledFill: Color
  - DisplayMode: Enum (Disabled, Edit, View)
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

Additional if child of AutoLayout GroupContainer:
  - FillPortions: Number
  - AlignInContainer: Enum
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
  - DisplayMode: Enum (Disabled, Edit, View)
  - Font: Enum
  - FontColor: Color
  - FontItalic: Boolean
  - FontSize: Number
  - FontStrikethrough: Boolean
  - FontUnderline: Boolean
  - FontWeight: Enum (Bold, Lighter, Normal, Semibold)
  - Height: Number
  - Label: Text
  - LabelPosition: Enum (Toggle.LabelPosition: Above, After, Before)
  - OnCheck: Boolean
  - OnSelect: Boolean
  - OnUncheck: Boolean
  - ToggleSize: Number
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional if child of AutoLayout GroupContainer:
  - FillPortions: Number
  - AlignInContainer: Enum

Output Properties (notable):
  - Checked: Boolean
```

### Badge

```
Control Badge
Family: FluentV9

Input Properties (22):
  - AccessibleLabel: Text
  - Align: Enum (Center, Justify, Left, Right)
  - Appearance: Enum (BadgeCanvas.Appearance: Filled, Ghost, Outline, Tint)
  - BasePaletteColor: Color
  - Content: Text
  - ContentLanguage: Text
  - DisplayMode: Enum (Disabled, Edit, View)
  - Font: Enum
  - FontColor: Color
  - FontItalic: Boolean
  - FontSize: Number
  - FontStrikethrough: Boolean
  - FontUnderline: Boolean
  - FontWeight: Enum (Bold, Lighter, Normal, Semibold)
  - Height: Number
  - Shape: Enum (BadgeCanvas.Shape: Circular, Rounded, Square)
  - ThemeColor: Enum (BadgeCanvas.ThemeColor: Brand, Danger, Important, Informative, Severe, Subtle, Success, Warning)
  - VerticalAlign: Enum (Bottom, Middle, Top)
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional if child of AutoLayout GroupContainer:
  - FillPortions: Number
  - AlignInContainer: Enum
```

## Shared Component YAML

### Screen Shell (conRoot)

Every screen must start with this root container. Never change Width, Height, LayoutAlignItems, or LayoutGap.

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
      # Nav bar (Top Nav Bar or Back Nav Bar)
      # Content area (FillPortions: =1)
      # No bottom nav bar for this desktop app
```

### Top Nav Bar

Used on Lists and Items screens. Height is fixed at 64px. Title and dark-mode toggle. The Settings button navigates to the Settings screen.

Replace `[SCREEN_TITLE]` only.

```yaml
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
            FillPortions: =0
      - conNavSpacer:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =1
            LayoutDirection: =LayoutDirection.Horizontal
      - conNavActions:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =0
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

Used on AddList and Settings screens. Replace `[SCREEN_TITLE]`, `[BACK_TARGET]`, `[BACK_TRANSITION]`.

```yaml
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
            LayoutDirection: =LayoutDirection.Horizontal
            LayoutAlignItems: =LayoutAlignItems.Center
            LayoutJustifyContent: =LayoutJustifyContent.Center
          Children:
            - txtBackNavTitle:
                Control: ModernText
                Properties:
                  Text: ="[SCREEN_TITLE]"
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
            LayoutDirection: =LayoutDirection.Horizontal
```

### Form Screen Shell

Used on AddList screen. Provides Back Nav Bar at top, scrollable form area in the middle, Cancel/Save footer at the bottom.

```yaml
Screens:
  [SCREEN_NAME]:
    Properties:
      Fill: =varTheme.background
    Children:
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
                  - conNavTitleWrapper:
                      Control: GroupContainer
                      Variant: AutoLayout
                      Properties:
                        Fill: =RGBA(0,0,0,0)
                        FillPortions: =1
                        LayoutDirection: =LayoutDirection.Horizontal
                        LayoutAlignItems: =LayoutAlignItems.Center
                        LayoutJustifyContent: =LayoutJustifyContent.Center
                      Children:
                        - txtNavTitle:
                            Control: ModernText
                            Properties:
                              Text: ="[SCREEN_TITLE]"
                              Size: =17
                              FontWeight: =FontWeight.Semibold
                              Color: =varTheme.textPrimary
                              AutoHeight: =false
                              Height: =32
            - conScrollContent:
                Control: GroupContainer
                Variant: AutoLayout
                Properties:
                  Fill: =varTheme.background
                  FillPortions: =1
                  Width: =Parent.Width
                  LayoutDirection: =LayoutDirection.Vertical
                  LayoutAlignItems: =LayoutAlignItems.Stretch
                  LayoutGap: =16
                  LayoutOverflowY: =LayoutOverflow.Scroll
                  PaddingLeft: =16
                  PaddingRight: =16
                  PaddingTop: =24
                  PaddingBottom: =16
                Children:
                  # Form fields go here
            - conFooter:
                Control: GroupContainer
                Variant: AutoLayout
                Properties:
                  Fill: =varTheme.surface
                  Height: =80
                  Width: =Parent.Width
                  FillPortions: =0
                  BorderStyle: =BorderStyle.None
                  LayoutDirection: =LayoutDirection.Horizontal
                  LayoutAlignItems: =LayoutAlignItems.Center
                  LayoutGap: =12
                  PaddingLeft: =16
                  PaddingRight: =16
                  DropShadow: =DropShadow.Regular
                Children:
                  - btnCancel:
                      Control: Button
                      Properties:
                        Text: ="Cancel"
                        Appearance: ='ButtonCanvas.Appearance'.Secondary
                        FontColor: =varTheme.textSecondary
                        Height: =48
                        FillPortions: =1
                        OnSelect: =[CANCEL_ACTION]
                  - btnSave:
                      Control: Button
                      Properties:
                        Text: ="[SAVE_LABEL]"
                        Appearance: ='ButtonCanvas.Appearance'.Primary
                        BasePaletteColor: =varTheme.accent
                        FontColor: =varTheme.onAccent
                        Height: =48
                        FillPortions: =1
                        OnSelect: =[SAVE_ACTION]
```

### Empty State

Used inside gallery content areas on Lists and Items screens.

Replace `[ICON_NAME]`, `[HEADING_TEXT]`, `[SUBTEXT]`, `[galName]`.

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
            Icon: ="[ICON_NAME]"
            Appearance: ='ButtonCanvas.Appearance'.Transparent
            FontColor: =varTheme.textSecondary
            Height: =56
            Width: =56
            FillPortions: =0
            DisplayMode: =DisplayMode.View
      - lblEmptyHeading:
          Control: ModernText
          Properties:
            Text: ="[HEADING_TEXT]"
            Size: =16
            FontWeight: =FontWeight.Semibold
            Color: =varTheme.textPrimary
            AutoHeight: =true
      - lblEmptySubtext:
          Control: ModernText
          Properties:
            Text: ="[SUBTEXT]"
            Size: =13
            Color: =varTheme.textSecondary
            AutoHeight: =true
```

---

## Per-Screen Specifications

### Lists

- **File:** Lists.pa.yaml
- **Purpose:** Main landing screen. Displays all grocery lists in a gallery. Clicking a list row sets `varSelectedList` and navigates to the Items screen. A prominent "New List" button at the top-right of the nav bar navigates to AddList.
- **Layout:** VerticalAutoLayout. conRoot fills screen. conNavBar (64px, FillPortions=0). conContent (FillPortions=1, scrollable). No footer/bottom bar.
- **Key Controls:**
  - Top Nav Bar (shared component, title = "My Grocery Lists") with New List button added to conNavActions — a Button with `Layout: IconBefore`, `Icon: "Add"`, `Text: "New List"`, `Appearance: Primary`, `BasePaletteColor: varTheme.accent`, `FontColor: varTheme.onAccent`, `Height: =44`
  - `galLists` — Vertical Gallery, `Items: =colLists`, `Width: =Parent.Width`, `FillPortions: =1`, `Visible: =CountRows(galLists.AllItems) > 0`, `TemplateSize: =80`, `TemplatePadding: =0`, `ShowScrollbar: =false`, `Fill: =RGBA(0,0,0,0)`
  - Inside each gallery row template:
    - `conListRow` — horizontal AutoLayout container, `Fill: =varTheme.surface`, `Height: =72`, `PaddingLeft: =16`, `PaddingRight: =16`, `LayoutAlignItems: =LayoutAlignItems.Center`, `LayoutGap: =12`
    - `conListRowText` — vertical AutoLayout, `FillPortions: =1`, contains `lblListName` (Size=18, Semibold, `Color: =varTheme.textPrimary`, `Text: =ThisItem.Name`, `AutoHeight: =false`, `Height: =24`) and `lblListProgress` (Size=13, `Color: =varTheme.textSecondary`, `Text: =ThisItem.CheckedCount & " of " & ThisItem.ItemCount & " items"`, `AutoHeight: =false`, `Height: =18`)
    - `bdgListCount` — Badge, `Content: =Text(ThisItem.ItemCount)`, `Appearance: ='BadgeCanvas.Appearance'.Filled`, `BasePaletteColor: =varTheme.accent`, `Shape: ='BadgeCanvas.Shape'.Rounded`, `FillPortions: =0`
    - `btnListRowChevron` — Button, `Layout: IconOnly`, `Icon: "ChevronRight"`, `Appearance: Transparent`, `FontColor: =varTheme.textSecondary`, `Height: =44`, `Width: =32`, `FillPortions: =0`
    - `recListSeparator` — Rectangle, `Fill: =varTheme.border`, `Height: =1`, `Width: =Parent.Width`, `Y: =79`
  - A transparent overlay Button (`btnListRowSelect`) covering the row, `Fill: =RGBA(0,0,0,0)`, `BorderThickness: =0`, `Height: =72`, `Width: =Parent.Width`, `OnSelect: =Set(varSelectedList, ThisItem); Navigate(Items, ScreenTransition.Cover)`
  - Empty state (shared component): `[ICON_NAME]`="InboxEmpty", `[HEADING_TEXT]`="No lists yet", `[SUBTEXT]`="Tap New List to create your first grocery list", `[galName]`=galLists
- **Shared Components:** Top Nav Bar (title = "My Grocery Lists", add "New List" button in conNavActions before the dark-mode button), Empty State
- **Data Binding:** `galLists.Items = colLists`; `OnSelect` sets `varSelectedList = ThisItem` then navigates to Items
- **Navigation:**
  - Row tap → Navigate(Items, ScreenTransition.Cover)
  - "New List" button → Navigate(AddList, ScreenTransition.Cover)
  - Settings icon → Navigate(Settings, ScreenTransition.Cover)
- **State:** No OnVisible state needed (colLists already populated from App.OnStart)
- **Theme usage:** Screen `Fill: =varTheme.background`; all text/fill colors via `varTheme`

---

### Items

- **File:** Items.pa.yaml
- **Purpose:** Shows all items belonging to `varSelectedList`. Users can check off items. An inline "Add item" row at the bottom of the content area lets users type a new item name and confirm with a button. A progress stat shows how many items are checked.
- **Layout:** VerticalAutoLayout. conRoot fills screen. conNavBar (64px). conStatsRow (96px, FillPortions=0) showing progress stats. conContent (FillPortions=1, scrollable) containing the items gallery and empty state. conAddItemBar (64px, FillPortions=0) at the bottom — sticky inline add-item area.
- **Key Controls:**
  - Top Nav Bar (shared component, title = `=varSelectedList.Name`) — replace txtNavTitle.Text with `=varSelectedList.Name`
  - `conStatsRow` — horizontal AutoLayout, `Height: =96`, `FillPortions: =0`, `Width: =Parent.Width`, `Fill: =varTheme.surfaceAlt`, `PaddingLeft: =16`, `PaddingRight: =16`, `LayoutAlignItems: =LayoutAlignItems.Stretch`, `LayoutGap: =16`:
    - Stat card 1: `conStatChecked` — vertical AutoLayout, `FillPortions: =1`, `Fill: =varTheme.surface`, `RadiusTopLeft/TopRight/BottomLeft/BottomRight: =12`, `PaddingLeft: =16`, `PaddingTop: =16`, `DropShadow: =DropShadow.Semilight`; contains `txtStatVal` (`Text: =Text(varSelectedList.CheckedCount)`, `Size: =28`, `FontWeight: =Bold`, `Color: =varTheme.accent`) and `txtStatLbl` (`Text: ="Checked"`, `Size: =12`, `Color: =varTheme.textSecondary`)
    - Stat card 2: `conStatTotal` — same structure, `txtStatVal.Text: =Text(varSelectedList.ItemCount)`, `txtStatLbl.Text: ="Total items"`
  - `galItems` — Vertical Gallery, `Items: =Filter(colItems, ListID = varSelectedList.ID)`, `Width: =Parent.Width`, `FillPortions: =1`, `Visible: =CountRows(galItems.AllItems) > 0`, `TemplateSize: =64`, `TemplatePadding: =0`, `ShowScrollbar: =false`, `Fill: =RGBA(0,0,0,0)`
    - Row template:
      - `conItemRow` — horizontal AutoLayout, `Height: =56`, `Fill: =If(ThisItem.IsChecked, varTheme.surfaceAlt, varTheme.surface)`, `PaddingLeft: =16`, `PaddingRight: =16`, `LayoutAlignItems: Center`, `LayoutGap: =12`
      - `btnCheckmark` — Button, `Layout: IconOnly`, `Icon: =If(ThisItem.IsChecked, "CheckmarkCircle", "Add")`, `IconStyle: =If(ThisItem.IsChecked, 'ButtonCanvas.IconStyle'.Filled, 'ButtonCanvas.IconStyle'.Outline)`, `FontColor: =If(ThisItem.IsChecked, varTheme.accent, varTheme.textSecondary)`, `Appearance: Transparent`, `Height: =44`, `Width: =44`, `FillPortions: =0`, `OnSelect: =Patch(colItems, ThisItem, {IsChecked: !ThisItem.IsChecked}); Patch(colLists, varSelectedList, {CheckedCount: CountRows(Filter(colItems, ListID=varSelectedList.ID, IsChecked=true))}); Set(varSelectedList, LookUp(colLists, ID=varSelectedList.ID))`
      - `lblItemName` — ModernText, `Text: =ThisItem.Name`, `Size: =16`, `Color: =If(ThisItem.IsChecked, varTheme.textSecondary, varTheme.textPrimary)`, `AutoHeight: =false`, `Height: =24`, `FillPortions: =1`, `Strikethrough: =ThisItem.IsChecked`
      - `recItemSeparator` — Rectangle, `Fill: =varTheme.border`, `Height: =1`, `Width: =Parent.Width`, `Y: =63`
  - Empty state (shared): `[ICON_NAME]`="InboxEmpty", `[HEADING_TEXT]`="No items yet", `[SUBTEXT]`="Add your first item below", `[galName]`=galItems
  - `conAddItemBar` — horizontal AutoLayout, `Fill: =varTheme.surface`, `Height: =64`, `FillPortions: =0`, `Width: =Parent.Width`, `LayoutAlignItems: Center`, `LayoutGap: =8`, `PaddingLeft: =16`, `PaddingRight: =8`, `BorderStyle: =BorderStyle.None`, `DropShadow: =DropShadow.Regular`:
    - `inpNewItem` — ModernTextInput, `Placeholder: ="Add an item..."`, `Default: =varNewItemName`, `FillPortions: =1`, `Height: =44`, `BasePaletteColor: =varTheme.accent`, `Fill: =varTheme.surfaceAlt`, `Color: =varTheme.textPrimary`, `OnChange: =Set(varNewItemName, inpNewItem.Text)`
    - `btnAddItem` — Button, `Layout: IconOnly`, `Icon: "Add"`, `IconStyle: Filled`, `Appearance: Primary`, `BasePaletteColor: =varTheme.accent`, `FontColor: =varTheme.onAccent`, `Height: =44`, `Width: =44`, `FillPortions: =0`, `DisplayMode: =If(Trim(varNewItemName) = "", DisplayMode.Disabled, DisplayMode.Edit)`, `OnSelect: =Collect(colItems, {ID: varNextItemID, ListID: varSelectedList.ID, Name: Trim(varNewItemName), IsChecked: false}); Patch(colLists, varSelectedList, {ItemCount: varSelectedList.ItemCount + 1}); Set(varSelectedList, LookUp(colLists, ID=varSelectedList.ID)); Set(varNextItemID, varNextItemID + 1); Set(varNewItemName, "")`
- **Shared Components:** Top Nav Bar (title = `=varSelectedList.Name`), Empty State
- **Data Binding:** `galItems.Items = Filter(colItems, ListID = varSelectedList.ID)`; checkmark button patches `colItems` and `colLists`
- **Navigation:**
  - Back button in nav bar → Navigate(Lists, ScreenTransition.UnCover) — NOTE: on Items screen, use Back Nav Bar instead of Top Nav Bar so there is a back button
  - Settings icon → Navigate(Settings, ScreenTransition.Cover)
- **State:** `OnVisible: =Set(varNewItemName, "")`
- **Theme usage:** Screen `Fill: =varTheme.background`; checked item rows use `varTheme.surfaceAlt`; checked item text uses `varTheme.textSecondary` with `Strikethrough: =true`

**Important note for Items screen:** Use the **Back Nav Bar** (not the Top Nav Bar) so there is a back chevron. The title dynamically shows `=varSelectedList.Name`. The settings button should still be included — add it to the back nav bar's right side by adding a `conBackNavRightAction` spacer and settings button on the right, mirroring the Back Nav Bar shared component but with an added settings button on the right. Specifically: after `conBackNavSpacer` (Width=52), add a `btnItemsSettings` Button (`Layout: IconOnly`, `Icon: "Settings"`, `Appearance: Transparent`, `FontColor: =varTheme.textSecondary`, `Height: =44`, `Width: =44`, `OnSelect: =Navigate(Settings, ScreenTransition.Cover)`).

---

### AddList

- **File:** AddList.pa.yaml
- **Purpose:** Form screen for creating a new grocery list. Single text input for the list name. Cancel returns to Lists; Save creates the list and navigates to Items.
- **Layout:** Form Screen Shell (shared component). Back Nav Bar at top (title="New List", back=Lists). Scrollable form content area. Cancel/Save footer.
- **Key Controls:**
  - Form Screen Shell (from Shared Component YAML section), substitutions:
    - `[SCREEN_NAME]` = AddList
    - `[BACK_TARGET]` = Lists
    - `[BACK_TRANSITION]` = ScreenTransition.UnCover
    - `[SCREEN_TITLE]` = "New List"
    - `[CANCEL_ACTION]` = `Navigate(Lists, ScreenTransition.UnCover)`
    - `[SAVE_LABEL]` = "Create List"
    - `[SAVE_ACTION]` = see below
  - Inside `conScrollContent`, add:
    - A `ModernText` headline: `Text: ="What do you need?"`, `Size: =28`, `FontWeight: =FontWeight.Bold`, `Color: =varTheme.textPrimary`, `AutoHeight: =true`
    - A `ModernText` subtitle: `Text: ="Give your list a descriptive name."`, `Size: =15`, `Color: =varTheme.textSecondary`, `AutoHeight: =true`
    - Form Field — Text Input (from ComponentLibrary):
      - `[LABEL_TEXT]` = "List Name"
      - `[PLACEHOLDER_TEXT]` = "e.g. Weekly Groceries"
      - `[VAR_VALUE]` = varNewListName
  - `btnSave.OnSelect`:
    ```
    =If(Trim(varNewListName) = "", false,
      Collect(colLists, {ID: varNextListID, Name: Trim(varNewListName), ItemCount: 0, CheckedCount: 0});
      Set(varSelectedList, LookUp(colLists, ID = varNextListID));
      Set(varNextListID, varNextListID + 1);
      Set(varNewListName, "");
      Navigate(Items, ScreenTransition.Cover)
    )
    ```
  - `btnSave.DisplayMode`: `=If(Trim(varNewListName) = "", DisplayMode.Disabled, DisplayMode.Edit)`
- **Shared Components:** Form Screen Shell (Back Nav Bar + scrollable content + Cancel/Save footer)
- **Data Binding:** `varNewListName` bound to the name input; on save, `Collect(colLists, ...)` adds the new list
- **Navigation:**
  - Back / Cancel → Navigate(Lists, ScreenTransition.UnCover)
  - Save → Navigate(Items, ScreenTransition.Cover) after creating the list
- **State:** `OnVisible: =Set(varNewListName, "")`
- **Theme usage:** Screen `Fill: =varTheme.background`

---

### Settings

- **File:** Settings.pa.yaml
- **Purpose:** User preferences panel. Exposes the dark/light mode toggle. Accessible from the nav bar Settings icon on any screen.
- **Layout:** VerticalAutoLayout. Back Nav Bar at top (title="Settings", back=Lists). Single scrollable content area with the theme toggle card.
- **Key Controls:**
  - Back Nav Bar (shared component): `[SCREEN_TITLE]` = "Settings", `[BACK_TARGET]` = Lists, `[BACK_TRANSITION]` = ScreenTransition.UnCover
  - `conScrollContent` — vertical AutoLayout, `FillPortions: =1`, `Fill: =varTheme.background`, `Width: =Parent.Width`, `LayoutAlignItems: =LayoutAlignItems.Stretch`, `LayoutOverflowY: =LayoutOverflow.Scroll`, `PaddingLeft: =16`, `PaddingRight: =16`, `PaddingTop: =24`, `LayoutGap: =16`
    - `txtSettingsHeadline` — ModernText, `Text: ="Preferences"`, `Size: =24`, `FontWeight: =FontWeight.Bold`, `Color: =varTheme.textPrimary`, `AutoHeight: =true`
    - Form Field — Toggle Row (from ComponentLibrary):
      - `[LABEL_TEXT]` = "Dark Mode"
      - `[DESCRIPTION_TEXT]` = "Switch between dark and light theme"
      - `[VAR_BOOL]` = varDarkMode
      - `togField.OnCheck: =ToggleTheme()`
      - `togField.OnUncheck: =ToggleTheme()`
      - `togField.BasePaletteColor: =varTheme.accent`
      - `togField.Checked: =varDarkMode`
- **Shared Components:** Back Nav Bar (title="Settings", back=Lists, transition=UnCover)
- **Data Binding:** `varDarkMode` Boolean, `varTheme` Record
- **Navigation:** Back button → Navigate(Lists, ScreenTransition.UnCover)
- **State:** No OnVisible state needed; `varDarkMode` and `varTheme` are set at App level
- **Theme usage:** Screen `Fill: =varTheme.background`; all colors via `varTheme`

---

## TechnicalGuide Key Conventions

Screen builders must follow these YAML syntax rules:

### Formula prefix
Every property value that is a formula must start with `=`:
```yaml
Fill: =varTheme.background
Text: ="Hello"
Height: =64
```

### Multi-line formulas
Use `|-` block scalar. The `=` prefix goes on the first content line:
```yaml
OnSelect: |-
  =Set(x, 1);
  Set(y, 2)
```

### String quoting
If a plain string value contains `: ` (colon-space), wrap in quotes:
```yaml
# WRONG
HintText: =Label: enter a value
# RIGHT
HintText: ="Label: enter a value"
```

### Record literals must be quoted
Power Fx record literals contain `:` which YAML parses as a mapping key:
```yaml
# WRONG
Default: ={Value: "Tab1"}
# RIGHT
Default: '={Value: "Tab1"}'
```

### Enum escaping
Enum names containing dots require single-quote escaping in Power Fx:
```yaml
Appearance: ='ButtonCanvas.Appearance'.Primary
Layout: ='ButtonCanvas.Layout'.IconBefore
IconStyle: ='ButtonCanvas.IconStyle'.Filled
Appearance: ='BadgeCanvas.Appearance'.Filled
ThemeColor: ='BadgeCanvas.ThemeColor'.Brand
Shape: ='BadgeCanvas.Shape'.Rounded
LabelPosition: ='Toggle.LabelPosition'.After
```

### Colors — never hardcode
All colors must use `varTheme` tokens. The only allowed hardcoded color is `RGBA(0,0,0,0)` for fully transparent:
```yaml
Fill: =varTheme.surface        # CORRECT
Fill: =RGBA(0,0,0,0)           # CORRECT (transparent only)
Fill: =Color.White             # WRONG — breaks dark mode
Fill: =RGBA(255,255,255,1)     # WRONG — breaks dark mode
```

### AutoLayout key rules
- Root container: `Height: =Parent.Height`, `Width: =Parent.Width`, `LayoutAlignItems: =LayoutAlignItems.Stretch`, `LayoutGap: =0`
- Fixed bars (nav, footer): explicit `Height` AND `FillPortions: =0`
- Scrollable content: `FillPortions: =1` AND `LayoutOverflowY: =LayoutOverflow.Scroll`
- Gallery controls: always set `Width: =Parent.Width` explicitly (galleries do not auto-stretch)
- Every vertical GroupContainer: `LayoutAlignItems: =LayoutAlignItems.Stretch` + `Width: =Parent.Width`

### Icon names
Only use confirmed valid Fluent icon names: `Add`, `Dismiss`, `ChevronLeft`, `ChevronRight`, `ArrowLeft`, `Search`, `Settings`, `Home`, `History`, `CheckmarkCircle`, `Edit`, `Delete`, `Filter`, `MoreHorizontal`, `Person`, `Calendar`, `Warning`, `Info`, `InboxEmpty`, `WeatherSunny`, `Moon`, `People`, `Organization`, `PeopleSearch`.

Do NOT use: `Dashboard`, `Board`, `WeatherMoon`, `Kanban`, `Analytics` — these render as placeholder circles.

### Screen transitions
- Navigating deeper (list → detail, main → form): `ScreenTransition.Cover`
- Navigating back: `ScreenTransition.UnCover`
- Top-level section changes: `ScreenTransition.Fade`
- Same-screen nav item tapped: `ScreenTransition.None`

### FillPortions required for fixed-size children
Every child of an AutoLayout container must set `FillPortions: =0` if it has a fixed `Width`/`Height`. Without this, the container silently overrides the fixed size.

### GroupContainer borders
GroupContainers default to a visible border. Always set `BorderStyle: =BorderStyle.None` on nav bars, bottom bars, and any container that should be borderless.
