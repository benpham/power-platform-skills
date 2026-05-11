# Canvas App Plan

## App Requirements

**App:** Employee Directory

**User preferences (from wizard):**
- Target users & device: All employees on desktop (multi-column, keyboard-friendly, data-dense layout)
- Aesthetic direction: Bold & High-Contrast (strong colors, prominent typography, easy scanning)
- Features:
  - Search & filter by department/role
  - Employee profile details (photo, contact info, bio, skills, reporting manager)
  - Org chart / hierarchy view (visual tree showing who reports to whom)
  - Favorites & quick contacts (bookmark colleagues for fast access)
- Reference image: none provided

## Working Directory

/Users/benpham/Projects/CanvasPluginTest/power-platform-skills/employee-directory-bold

## Discovery Summary

- Controls available: 121 — notable: `Avatar`, `Badge`, `ModernCard`, `Gallery`, `ModernTabList`, `ModernTextInput`, `ModernCombobox`, `ModernDropdown`, `Button`, `GroupContainer`, `ModernText`, `Toggle`, `Image`, `Rectangle`, `ModernIcon`, `Progress`
- Data sources: none connected
- Connectors: none connected

## Data Source Schemas

No data sources connected. All data is seeded via `ClearCollect` in `App.OnStart` into `colEmployees` (see Named Variables section for full schema).

## API Details

No connectors connected.

## Screens

| Screen | File | Purpose | Key Controls |
|--------|------|---------|--------------|
| Directory | Directory.pa.yaml | Main employee browse — searchable, filterable multi-column card grid | Gallery, ModernCard, Avatar, Badge, ModernTextInput, ModernCombobox |
| Profile | Profile.pa.yaml | Full employee profile — photo, contact, bio, skills, manager chain | Avatar, Badge, GroupContainer, ModernText, Button, Image |
| OrgChart | OrgChart.pa.yaml | Visual hierarchy tree — who reports to whom | GroupContainer, Avatar, ModernText, Button, Rectangle |
| Favorites | Favorites.pa.yaml | Bookmarked colleagues for fast access — same card grid pattern | Gallery, ModernCard, Avatar, Badge, Button |
| Settings | Settings.pa.yaml | App preferences — dark/light mode toggle | Toggle, ModernText, GroupContainer |

## Aesthetic Direction

**Bold & High-Contrast — Editorial Command Center**

Designed for power users who scan hundreds of names daily. Near-black deep navy backgrounds with electric teal accents that draw the eye to actionable elements. Typography is unapologetically large for names, compact for metadata. Every card is a precise information block.

- **Dark palette** (default): background `RGBA(10,10,15,1)`, surface `RGBA(22,22,32,1)`, surfaceAlt `RGBA(34,34,48,1)`, textPrimary `RGBA(240,240,255,1)`, textSecondary `RGBA(140,140,170,1)`, accent `RGBA(0,210,180,1)`, onAccent `RGBA(10,10,15,1)`, border `RGBA(255,255,255,0.08)`, success `RGBA(52,199,89,1)`, error `RGBA(255,69,58,1)`, warning `RGBA(255,159,10,1)`
- **Light palette**: background `RGBA(245,245,250,1)`, surface `RGBA(255,255,255,1)`, surfaceAlt `RGBA(235,235,245,1)`, textPrimary `RGBA(18,18,30,1)`, textSecondary `RGBA(90,90,120,1)`, accent `RGBA(0,160,140,1)`, onAccent `RGBA(255,255,255,1)`, border `RGBA(0,0,0,0.08)`, success `RGBA(40,167,69,1)`, error `RGBA(220,53,69,1)`, warning `RGBA(255,140,0,1)`
- **Accent color**: `RGBA(0,210,180,1)` dark / `RGBA(0,160,140,1)` light (electric teal)
- **Layout strategy**: AutoLayout throughout. Root container `Vertical`, `LayoutAlignItems: Stretch`. Top nav bar `Height: 64`, `FillPortions: 0`. Content area `FillPortions: 1`, `LayoutOverflowY: Scroll`. Bottom nav bar `Height: 60`, `FillPortions: 0`. Desktop-first — no bottom nav; instead a fixed-width left sidebar (64px icon rail) is the primary navigation surface.

  **Navigation structure (desktop):** Horizontal root splits into a 64px vertical icon-rail sidebar (`FillPortions: 0`) and the main content area (`FillPortions: 1`). The sidebar contains icon-only `Button` controls for each section. The top of the main content area has a 64px top bar with search input and dark-mode toggle.

- **Typography scale**: Hero name 22px Bold, section header 18px Semibold, card title 15px Semibold, body 13px Normal, caption/metadata 12px Normal
- **Border radius scale**: cards 12px, badges 100px (pill), inputs 8px, avatars circular
- **Spacing**: `PaddingLeft/Right` on main containers 24px, card internal padding 16px, grid gap 16px, row gap 12px

## Named Variables and Shared State

### Theme Variables (required in every app)

All apps include a dark/light mode system. The following variables are initialised in `App.OnStart` (already written to `App.pa.yaml`):

```
Set(varDarkMode, false);
Set(varTheme,
  If(varDarkMode,
    {
      background:    RGBA(10, 10, 15, 1),
      surface:       RGBA(22, 22, 32, 1),
      surfaceAlt:    RGBA(34, 34, 48, 1),
      textPrimary:   RGBA(240, 240, 255, 1),
      textSecondary: RGBA(140, 140, 170, 1),
      accent:        RGBA(0, 210, 180, 1),
      onAccent:      RGBA(10, 10, 15, 1),
      border:        RGBA(255, 255, 255, 0.08),
      success:       RGBA(52, 199, 89, 1),
      error:         RGBA(255, 69, 58, 1),
      warning:       RGBA(255, 159, 10, 1)
    },
    {
      background:    RGBA(245, 245, 250, 1),
      surface:       RGBA(255, 255, 255, 1),
      surfaceAlt:    RGBA(235, 235, 245, 1),
      textPrimary:   RGBA(18, 18, 30, 1),
      textSecondary: RGBA(90, 90, 120, 1),
      accent:        RGBA(0, 160, 140, 1),
      onAccent:      RGBA(255, 255, 255, 1),
      border:        RGBA(0, 0, 0, 0.08),
      success:       RGBA(40, 167, 69, 1),
      error:         RGBA(220, 53, 69, 1),
      warning:       RGBA(255, 140, 0, 1)
    }
  )
);
```

The dark/light toggle (in the top bar, top-right corner, and on the Settings screen) runs:

```
Set(varDarkMode, !varDarkMode);
Set(varTheme,
  If(varDarkMode,
    {
      background:    RGBA(10, 10, 15, 1),
      surface:       RGBA(22, 22, 32, 1),
      surfaceAlt:    RGBA(34, 34, 48, 1),
      textPrimary:   RGBA(240, 240, 255, 1),
      textSecondary: RGBA(140, 140, 170, 1),
      accent:        RGBA(0, 210, 180, 1),
      onAccent:      RGBA(10, 10, 15, 1),
      border:        RGBA(255, 255, 255, 0.08),
      success:       RGBA(52, 199, 89, 1),
      error:         RGBA(255, 69, 58, 1),
      warning:       RGBA(255, 159, 10, 1)
    },
    {
      background:    RGBA(245, 245, 250, 1),
      surface:       RGBA(255, 255, 255, 1),
      surfaceAlt:    RGBA(235, 235, 245, 1),
      textPrimary:   RGBA(18, 18, 30, 1),
      textSecondary: RGBA(90, 90, 120, 1),
      accent:        RGBA(0, 160, 140, 1),
      onAccent:      RGBA(255, 255, 255, 1),
      border:        RGBA(0, 0, 0, 0.08),
      success:       RGBA(40, 167, 69, 1),
      error:         RGBA(220, 53, 69, 1),
      warning:       RGBA(255, 140, 0, 1)
    }
  )
);
```

Every screen and container references `varTheme` for all color properties:
- Screen `Fill` → `=varTheme.background`
- Card / container fill → `=varTheme.surface`
- Nested card / alt row fill → `=varTheme.surfaceAlt`
- Primary label `Color` / `FontColor` → `=varTheme.textPrimary`
- Secondary label `Color` / `FontColor` → `=varTheme.textSecondary`
- Accent elements (active icon, highlighted button, badge background) → `=varTheme.accent`
- Text ON accent backgrounds → `=varTheme.onAccent`
- Separator lines / card borders → `=varTheme.border`

### Other Shared State

| Variable | Type | Purpose | Set in |
|----------|------|---------|--------|
| `varDarkMode` | Boolean | Dark/light mode flag | `App.OnStart`, dark mode toggle |
| `varTheme` | Record | Full color token record | `App.OnStart`, dark mode toggle |
| `varSelectedEmployee` | Record | Employee record currently being viewed in Profile | Directory/Favorites OnSelect, OrgChart OnSelect |
| `varSearchText` | Text | Current search string in Directory | Directory search input OnChange |
| `varDeptFilter` | Text | Current department filter ("All" or department name) | Directory dept dropdown OnChange |
| `varRoleFilter` | Text | Current role/title filter ("All" or a role keyword) | Directory role dropdown OnChange |
| `colEmployees` | Collection | All 20 mock employees | `App.OnStart` ClearCollect |
| `colDepartments` | Collection | Department list for filter dropdown | `App.OnStart` ClearCollect |
| `colFavorites` | Collection | Subset of colEmployees where IsFavorite = true | `App.OnStart`, toggled by favorite button on Profile/Directory |

### colEmployees Schema

Each record in `colEmployees` has these fields:

| Field | Power Fx Type | Example |
|-------|--------------|---------|
| `ID` | Number | 1 |
| `FullName` | Text | "Sarah Chen" |
| `Title` | Text | "VP of Engineering" |
| `Department` | Text | "Engineering" |
| `Email` | Text | "sarah.chen@contoso.com" |
| `Phone` | Text | "+1 (206) 555-0101" |
| `Bio` | Text | Long text paragraph |
| `Skills` | Text | Comma-separated skills string |
| `ManagerID` | Number | 0 (no manager) or another employee's ID |
| `IsFavorite` | Boolean | true / false |

Note: `Photo` is omitted from mock data — `Avatar` controls will use initials fallback (the `Name` property on `Avatar` auto-generates initials from `FullName`).

### Filtering Formula (use in Directory and Favorites galEmployees.Items)

```
Filter(
  colEmployees,
  (varSearchText = "" || StartsWith(FullName, varSearchText) || StartsWith(Title, varSearchText)),
  (varDeptFilter = "All" || Department = varDeptFilter)
)
```

For Favorites screen, wrap in an additional `IsFavorite = true` condition, or use `colFavorites` directly (which is pre-filtered at OnStart and refreshed when the user toggles favorites).

### Favorite Toggle Formula (use on Profile screen favorite button and Directory card)

```
If(varSelectedEmployee.IsFavorite,
  // Remove from favorites
  Patch(colEmployees, varSelectedEmployee, {IsFavorite: false});
  Set(varSelectedEmployee, LookUp(colEmployees, ID = varSelectedEmployee.ID));
  RemoveIf(colFavorites, ID = varSelectedEmployee.ID),
  // Add to favorites
  Patch(colEmployees, varSelectedEmployee, {IsFavorite: true});
  Set(varSelectedEmployee, LookUp(colEmployees, ID = varSelectedEmployee.ID));
  Collect(colFavorites, varSelectedEmployee)
)
```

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
  - FontColor: Color
  - FontItalic: Boolean
  - FontSize: Number
  - FontStrikethrough: Boolean
  - FontUnderline: Boolean
  - FontWeight: Enum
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
  - LayoutMinWidth, LayoutMaxWidth, LayoutMinHeight, LayoutMaxHeight: Number
  - FillPortions: Number
  - AlignInContainer: Enum (SetByContainer, Start, Center, End, Stretch)
```

Key usage notes:
- `Name` property accepts a text value; Avatar auto-generates initials from it (first letter of each word)
- `Image` accepts a Record (image source); when blank/empty, initials fallback is shown
- `Appearance: =Avatar.Appearance.Colorful` generates a consistent color per name (ideal for directory use)
- `Shape: =Avatar.Shape.Circular` for people; `Square` for org/entity
- `Badge` property shows an availability indicator dot — use `=Avatar.Badge.None` to hide it
- Does NOT have `OnSelect` — wrap in a `ModernCard` or overlay a transparent `Button` if click is needed

### Badge

```
Control Badge
Family: FluentV9

Input Properties (22):
  - AccessibleLabel: Text
  - Align: Enum (Center, Justify, Left, Right)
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
```

Key usage notes:
- `Content` is the label text shown inside the badge
- `ThemeColor` sets semantic color (use `Brand` for department, `Subtle` for neutral tags, `Success` for active status)
- `Appearance: =BadgeCanvas.Appearance.Tint` is the standard subtle background variant
- `Shape: =BadgeCanvas.Shape.Rounded` for pill-style department chips (most common)
- Does NOT have `OnSelect`

### ModernCard

```
Control ModernCard
Family: React

Input Properties (21):
  - AccessibleLabel: Text
  - BorderRadius: Number
  - ContentLanguage: Text
  - Description: Text
  - DisplayMode: Enum
  - DropShadow: Enum
      Enum name: DropShadow
      Enum values: Bold, ExtraBold, Light, None, Regular, Semibold, Semilight
  - HeaderImage: Image
  - HeaderImageAccessibleLabel: Text
  - Height: Number
  - Image: Image
  - ImageAccessibleLabel: Text
  - ImagePlacement: Enum
      Enum name: ImagePlacement
      Enum values: AfterHeader, BeforeHeader
  - ImagePosition: Enum
      Enum name: ImagePosition
      Enum values: Center, Fill, Fit, Stretch, Tile
  - LayoutDirection: Enum
      Enum name: LayoutDirection
      Enum values: Horizontal, Vertical
  - OnSelect: Boolean
  - Subtitle: Text
  - Title: Text
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number
```

Key usage notes:
- `Title`, `Subtitle`, `Description` are the three built-in text slots (no Children needed for basic cards)
- `OnSelect` is a Boolean property — set it to the formula to execute: `=Set(varSelectedEmployee, ThisItem); Navigate(Profile, ScreenTransition.Cover)`
- `DropShadow: =DropShadow.Semilight` for cards resting on a background
- `BorderRadius: =12` for consistent rounded corners
- `LayoutDirection: =LayoutDirection.Horizontal` puts the image on the left; `Vertical` puts it on top
- `Image` is an Image type — leave blank to show no image (Avatar is placed separately in a Gallery template)
- ModernCard does NOT support custom Children — it is a self-contained card with fixed slots

### Gallery

```
Control Gallery
Family: Classic

Variants: Vertical, Horizontal

Input Properties (27):
  - AccessibleLabel: Text
  - BorderColor: Color
  - BorderStyle: Enum (Dashed, Dotted, None, Solid)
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

Output Properties include: AllItems (Table), AllItemsCount (Number), Selected (Record), TemplateHeight (Number), TemplateWidth (Number)
```

Key usage notes:
- `Items` is a Table (collection or Filter formula)
- `TemplateSize` sets the row height (Vertical) or column width (Horizontal) in pixels
- `TemplatePadding` is spacing between template instances — set to `0` and handle internally
- `FillPortions: =1` required for the gallery to fill available vertical space in AutoLayout
- Children of Gallery have access to `ThisItem` — the current record
- Gallery does NOT have `OnSelect` directly — place a transparent `Button` or use `ModernCard` inside the template for click handling, OR set the gallery's template to have an `OnSelect` via a clickable child
- `Fill: =RGBA(0,0,0,0)` to make gallery background transparent (inherits screen background)
- `ShowScrollbar: =true` recommended for the directory list
- For the card grid layout: use `Variant: Horizontal` with `TemplateSize` set to card width, `Wrap` is not a Gallery property — instead use `Variant: Vertical` and a horizontal `GroupContainer` inside each template to simulate a grid row (or use `GroupContainer` with `Variant: GridLayout` outside the gallery for a true grid)

### ModernTabList

```
Control ModernTabList
Family: React

Input Properties (29):
  - AccessibleLabel: Text
  - Align: Enum (Center, Justify, Left, Right)
  - Alignment: Enum (Horizontal, Vertical)  — note: this is LayoutDirection enum
  - Appearance: Enum
      Enum name: TabListAppearance
      Enum values: FilledCircular, Subtle, SubtleCircular, Transparent
  - BasePaletteColor: Color
  - Color: Color
  - ContentLanguage: Text
  - Default: Record  — MUST be quoted YAML: '={Value: "TabName"}'
  - DisplayMode: Enum
  - Font: Enum
  - FontWeight: Enum
  - Height: Number
  - Italic: Boolean
  - ItemDisplayText: Text  — Power Fx column selector for display text from Items table
  - Items: Table
  - OnChange: Boolean
  - OnSelect: Boolean
  - PaddingBottom, PaddingLeft, PaddingRight, PaddingTop: Number
  - Size: Number
  - Strikethrough: Boolean
  - TabSize: Enum (Large, Medium, Small)
  - Underline: Boolean
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Output Properties include: Selected (Record) — use ModernTabList1.Selected.Value to get the selected tab's value
```

Key usage notes:
- `Items` is typically a hardcoded table: `=Table({Value: "Directory"}, {Value: "OrgChart"})`
- `Default` MUST be quoted due to YAML record literal issue: `'={Value: "Directory"}'`
- `Selected.Value` gives the currently selected tab text
- `Appearance: =TabListAppearance.Subtle` for the standard understated look
- `BasePaletteColor: =varTheme.accent` to color the active tab with the accent color
- `Color: =varTheme.textPrimary` for text color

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
  - BorderStyle: Enum (Dashed, Dotted, None, Solid)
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
  - PaddingBottom, PaddingLeft, PaddingRight, PaddingTop: Number
  - Placeholder: Text
  - RadiusBottomLeft, RadiusBottomRight, RadiusTopLeft, RadiusTopRight: Number
  - Required: Boolean
  - Size: Number
  - Strikethrough: Boolean
  - TriggerOutput: Enum (Delayed, FocusOut, Keypress)
  - Type: Enum (Multiline, Password, Search, SingleLine)
  - Underline: Boolean
  - ValidationState: Enum (Error, None)
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Output Properties include: Text (Text) — read the typed value via ModernTextInput1.Text
```

Key usage notes:
- `Type: =TextInputType.Search` adds a search icon inside the input
- `TriggerOutput: =TriggerOutput.Keypress` for live filtering as user types
- `OnChange: =Set(varSearchText, Self.Text)` to update the search variable
- `Placeholder: ="Search employees..."` for the search bar
- `BasePaletteColor: =varTheme.accent` to color the focus ring with the accent color
- `Appearance: =Appearance.Outline` for the standard bordered style
- Height is not reliably constrainable — wrap in a container if needed

### ModernCombobox

```
Control ModernCombobox
Family: React

Input Properties (41):
  - AccessibleLabel: Text
  - AllowExternalSelectedItems: Boolean
  - Appearance: Enum (FilledDarker, FilledLighter, Outline)
  - BasePaletteColor: Color
  - BorderColor, BorderStyle, BorderThickness: ...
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
  - PaddingBottom, PaddingLeft, PaddingRight, PaddingTop: Number
  - RadiusBottomLeft, RadiusBottomRight, RadiusTopLeft, RadiusTopRight: Number
  - Required: Boolean
  - SelectMultiple: Boolean
  - Size: Number
  - Strikethrough: Boolean
  - Underline: Boolean
  - ValidationState: Enum (Error, None)
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Output Properties include: Selected (Record), SelectedItems (Table), SearchText (Text)
```

Key usage notes:
- `Items: =colDepartments` (a table with a `Value` column)
- `ItemDisplayText: =ThisItem.Value` to display the `Value` column
- `Selected.Value` gives the chosen item's text value
- `OnChange: =Set(varDeptFilter, Self.Selected.Value)` to update the filter variable
- `IsSearchable: =true` to allow typing to filter the dropdown list
- `SelectMultiple: =false` for single-select department filter
- **Height constraint warning:** `ModernCombobox` does not reliably respect `Height`. Wrap it in a `GroupContainer` with `Variant: AutoLayout`, `LayoutDirection: Vertical`, fixed `Height: =44`, and `FillPortions: =0`, then set `FillPortions: =1` on the combobox itself to fill the wrapper.
- `Appearance: =Appearance.Outline` for bordered style

### ModernDropdown

```
Control ModernDropdown
Family: React

Input Properties (35):
  - AccessibleLabel: Text
  - Appearance: Enum (FilledDarker, FilledLighter, Outline)
  - BasePaletteColor: Color
  - BorderColor, BorderStyle, BorderThickness: ...
  - Color: Color
  - ContentLanguage: Text
  - Default: Record  — MUST be quoted YAML: '={Value: "All"}'
  - DisplayMode: Enum
  - Fill: Color
  - Font: Enum
  - FontWeight: Enum
  - Height: Number
  - Italic: Boolean
  - ItemDisplayText: Text
  - Items: Table
  - OnChange: Boolean
  - PaddingBottom, PaddingLeft, PaddingRight, PaddingTop: Number
  - RadiusBottomLeft, RadiusBottomRight, RadiusTopLeft, RadiusTopRight: Number
  - Required: Boolean
  - Size: Number
  - Strikethrough, Underline: Boolean
  - ValidationState: Enum (Error, None)
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Output Properties include: Selected (Record)
```

Key usage notes:
- `Items: =colDepartments` with `ItemDisplayText: =ThisItem.Value`
- `Default` MUST be quoted: `'={Value: "All"}'`
- `Selected.Value` gives the selected item
- `OnChange: =Set(varDeptFilter, Self.Selected.Value)`
- Simpler than `ModernCombobox` (no search) — use for the department filter dropdown

### Button

```
Control Button
Family: FluentV9

Input Properties (38):
  - AcceptsFocus: Boolean
  - AccessibleLabel: Text
  - Align: Enum (Center, Justify, Left, Right)
  - Appearance: Enum
      Enum name: ButtonCanvas.Appearance
      Enum values: Outline, Primary, Secondary, Subtle, Transparent
  - BasePaletteColor: Color
  - BorderColor: Color
  - BorderRadius: Number
  - BorderRadiusBottomLeft, BorderRadiusBottomRight, BorderRadiusTopLeft, BorderRadiusTopRight: Number
  - BorderStyle: Enum (Dashed, Dotted, None, Solid)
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
  - Icon: Text  — Fluent icon name (PascalCase string, e.g., "Person", "Star", "Search")
  - IconRotation: Number
  - IconStyle: Enum
      Enum name: ButtonCanvas.IconStyle
      Enum values: Filled, Outline
  - Layout: Enum
      Enum name: ButtonCanvas.Layout
      Enum values: IconAfter, IconBefore, IconOnly, TextOnly
  - OnSelect: Boolean
  - PaddingBottom, PaddingLeft, PaddingRight, PaddingTop: Number
  - Text: Text
  - VerticalAlign: Enum (Bottom, Middle, Top)
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number
```

Key usage notes:
- `Appearance: ='ButtonCanvas.Appearance'.Primary` for filled accent CTA buttons
- `Appearance: ='ButtonCanvas.Appearance'.Transparent` for icon-only nav/toolbar buttons
- `Appearance: ='ButtonCanvas.Appearance'.Subtle` for secondary actions
- `Layout: ='ButtonCanvas.Layout'.IconOnly` for icon-only buttons (set explicit Height and Width >= 44px)
- `Layout: ='ButtonCanvas.Layout'.IconBefore` for icon + text (most nav items)
- `Icon: ="Star"` / `"StarFilled"` for favorites toggle, `"Person"` for profile, `"People"` for org chart
- `BasePaletteColor: =varTheme.accent` to use the theme accent as the button color
- `FontColor: =varTheme.textPrimary` for transparent/subtle buttons; `FontColor: =varTheme.onAccent` for Primary buttons
- Minimum `Height: =44` for any interactive button
- `IconStyle: ='ButtonCanvas.IconStyle'.Filled` for active/selected state; `Outline` for inactive

### GroupContainer

```
Control GroupContainer
Family: Classic

Variants: AutoLayout, GridLayout, ManualLayout

Input Properties (all variants, 20):
  - BorderColor: Color
  - BorderStyle: Enum (Dashed, Dotted, None, Solid)
  - BorderThickness: Number
  - ContentLanguage: Text
  - DropShadow: Enum
      Enum name: DropShadow
      Enum values: Bold, ExtraBold, Light, None, Regular, Semibold, Semilight
  - EnableChildFocus: Boolean
  - Fill: Color
  - Height: Number
  - PaddingBottom, PaddingLeft, PaddingRight, PaddingTop: Number
  - RadiusBottomLeft, RadiusBottomRight, RadiusTopLeft, RadiusTopRight: Number
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional for AutoLayout (Vertical or Horizontal):
  - LayoutAlignItems: Enum (Center, End, Start, Stretch)
  - LayoutDirection: Enum (Horizontal, Vertical)
  - LayoutGap: Number
  - LayoutJustifyContent: Enum (Center, End, SpaceBetween, Start)
  - LayoutOverflowX: Enum (Hide, Scroll)
  - LayoutOverflowY: Enum (Hide, Scroll)
  - LayoutWrap: Boolean

Additional for GridLayout:
  - LayoutGap: Number
  - LayoutGridColumnMinWidth: Number
  - LayoutGridColumns: Number
  - LayoutGridRowMinHeight: Number
  - LayoutGridRows: Number
  - LayoutOverflowX, LayoutOverflowY: Enum (Hide, Scroll)

Additional if child of AutoLayout GroupContainer:
  - FillPortions: Number
  - AlignInContainer: Enum (SetByContainer, Start, Center, End, Stretch)
  - LayoutMinWidth, LayoutMaxWidth, LayoutMinHeight, LayoutMaxHeight: Number
```

Key usage notes:
- `GroupContainer` has NO `OnSelect` — cannot be clicked directly
- For clickable areas: use `ModernCard` (has `OnSelect`) or overlay a transparent `Button` / `Rectangle`
- Root screen container: `Variant: AutoLayout`, `LayoutDirection: =LayoutDirection.Vertical`, `LayoutAlignItems: =LayoutAlignItems.Stretch`, `Width: =Parent.Width`, `Height: =Parent.Height`, `LayoutGap: =0`
- Fixed-height children (nav bars): `FillPortions: =0` + explicit `Height`
- Scrollable content area: `FillPortions: =1` + `LayoutOverflowY: =LayoutOverflow.Scroll`
- `GridLayout` variant: set `LayoutGridColumns` (e.g., 3) and `LayoutGridColumnMinWidth` (e.g., 280) for a responsive card grid
- Separator lines: `Rectangle` control with `Height: =1`, `Fill: =varTheme.border`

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
  - DisplayMode: Enum
  - Fill: Color
  - Font: Enum
  - FontWeight: Enum (Bold, Lighter, Normal, Semibold)
  - Height: Number
  - Italic: Boolean
  - OnSelect: Boolean
  - PaddingBottom, PaddingLeft, PaddingRight, PaddingTop: Number
  - RadiusBottomLeft, RadiusBottomRight, RadiusTopLeft, RadiusTopRight: Number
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
```

Key usage notes:
- Use `ModernText` over classic `Label` for all text — it is the Fluent V9 equivalent
- `Color: =varTheme.textPrimary` for primary text; `Color: =varTheme.textSecondary` for metadata
- `FontWeight: =FontWeight.Bold` for hero names (22px); `Semibold` for section headers
- `AutoHeight: =true` on body text that wraps; `AutoHeight: =false` with fixed `Height` for single-line truncated text in gallery rows
- `Wrap: =true` for body/bio text; `Wrap: =false` for single-line labels
- `Fill: =RGBA(0,0,0,0)` to keep background transparent
- In a horizontal AutoLayout nav bar, set `AutoHeight: =false` and explicit `Height` (matching the container) to prevent layout interference with `FillPortions`
- `OnSelect` exists — `ModernText` CAN be clicked (useful for tappable names)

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

Output Properties: Checked (Boolean), DisplayMode, Height, Visible, Width
```

Key usage notes:
- `Checked: =varDarkMode` to bind to the theme variable
- `OnCheck` fires when toggled to true (dark mode ON): set theme to dark values
- `OnUncheck` fires when toggled to false (dark mode OFF): set theme to light values
- **Use `OnCheck` and `OnUncheck` separately** (not `OnSelect`) for the dark mode toggle:
  ```
  OnCheck: |-
    =Set(varDarkMode, true);
    Set(varTheme, { background: RGBA(10,10,15,1), ... })
  OnUncheck: |-
    =Set(varDarkMode, false);
    Set(varTheme, { background: RGBA(245,245,250,1), ... })
  ```
- `Label: ="Dark Mode"` with `LabelPosition: =Toggle.LabelPosition.Before`
- `BasePaletteColor: =varTheme.accent` colors the toggle track with the accent color
- `FontColor: =varTheme.textPrimary` for the label
- Minimum `Height: =44`

### Image

```
Control Image
Family: Classic

Input Properties (40):
  - AccessibleLabel: Text
  - ApplyEXIFOrientation: Boolean
  - BorderColor, BorderStyle, BorderThickness: ...
  - DisabledBorderColor, DisabledFill: Color
  - DisplayMode: Enum
  - Fill: Color
  - FlipHorizontal, FlipVertical: Boolean
  - FocusedBorderColor, FocusedBorderThickness: ...
  - Height: Number
  - HoverBorderColor, HoverFill: Color
  - Image: Image
  - ImagePosition: Enum (Center, Fill, Fit, Stretch, Tile)
  - ImageRotation: Enum (None, Rotate180, Rotate270, Rotate90)
  - OnSelect: Boolean
  - PaddingBottom, PaddingLeft, PaddingRight, PaddingTop: Number
  - PressedBorderColor, PressedFill: Color
  - RadiusBottomLeft, RadiusBottomRight, RadiusTopLeft, RadiusTopRight: Number
  - TabIndex: Number
  - Tooltip: Text
  - Transparency: Number
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number
```

Key usage notes:
- `Image: =varSelectedEmployee.Photo` — when Photo is blank, a transparent/empty image shows
- `ImagePosition: =ImagePosition.Fill` to cover the container; `Fit` to letterbox
- `RadiusBottomLeft/Right/TopLeft/Right: =100` for circular profile photo
- `Fill: =varTheme.surfaceAlt` as fallback background when no photo is available
- Has `OnSelect` — can be made clickable

### Rectangle

```
Control Rectangle
Family: Classic

Input Properties (20):
  - AccessibleLabel: Text
  - BorderColor, BorderStyle, BorderThickness: ...
  - ContentLanguage: Text
  - DisabledFill: Color
  - DisplayMode: Enum
  - Fill: Color
  - FocusedBorderColor, FocusedBorderThickness: ...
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
```

Key usage notes:
- Use as separator lines: `Height: =1`, `Fill: =varTheme.border`, `Width: =Parent.Width`
- Use as invisible clickable overlay on a `GroupContainer` (which has no `OnSelect`)
- `Fill: =RGBA(0,0,0,0)` + `BorderThickness: =0` for invisible overlay
- Has `OnSelect` — this is one of the approved workarounds for clickable containers

### ModernIcon

```
Control ModernIcon
Family: React

Input Properties (27):
  - AccessibleLabel: Text
  - BasePaletteColor: Color
  - BorderColor, BorderStyle, BorderThickness: ...
  - ContentLanguage: Text
  - DisplayMode: Enum
  - Fill: Color
  - Height: Number
  - Icon: Text  — Fluent icon name (PascalCase string)
  - IconColor: Color
  - IconStyle: Enum (Filled, Outline)
  - OnSelect: Boolean
  - PaddingBottom, PaddingLeft, PaddingRight, PaddingTop: Number
  - RadiusBottomLeft, RadiusBottomRight, RadiusTopLeft, RadiusTopRight: Number
  - Rotation: Number
  - Tooltip: Text
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number
```

Key usage notes:
- `Icon: ="OrgChart"` / `"Person"` / `"Star"` / `"Search"` / `"Settings"` — Fluent icon PascalCase names
- `IconColor: =varTheme.accent` for active icons; `IconColor: =varTheme.textSecondary` for inactive
- `IconStyle: =IconStyle.Filled` for active state; `Outline` for inactive
- Has `OnSelect` — can be made clickable (use instead of `Button` when you want just the icon glyph without button chrome)
- Minimum `Height: =44`, `Width: =44` for any interactive icon

### Progress

```
Control Progress
Family: FluentV9

Input Properties (16):
  - AccessibleLabel: Text
  - BasePaletteColor: Color
  - ContentLanguage: Text
  - DisplayMode: Enum
  - Height: Number
  - Indeterminate: Boolean
  - Max: Number
  - OnChange: Boolean
  - ProgressColor: Enum
      Enum name: Progress.ProgressColor
      Enum values: Brand, Error, Success, Warning
  - Shape: Enum
      Enum name: Progress.Shape
      Enum values: Rounded, Square
  - Thickness: Enum
      Enum name: Progress.Thickness
      Enum values: Large, Medium
  - Value: Number
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number
```

Key usage notes:
- Used on the Profile screen as a visual skill proficiency bar (decorative — no real data)
- `Value: =75` (0–100 scale by default, or set `Max` to match your scale)
- `ProgressColor: =Progress.ProgressColor.Brand` uses the app's brand/accent color
- `Shape: =Progress.Shape.Rounded` for softer appearance
- `Thickness: =Progress.Thickness.Medium`
- `Indeterminate: =false` for determinate progress bars

## Shared Component YAML

Any component that appears on more than one screen is defined here as exact YAML. Screen builders must copy this verbatim and substitute only the values marked with `[PLACEHOLDER]` comments.

### Navigation Architecture Note

This is a desktop app. Navigation uses a **left sidebar icon rail** (64px wide, full screen height) rather than a bottom nav bar. The top bar contains the app title / screen title, search (Directory screen only), and dark mode toggle.

The root container on every screen is a **horizontal** AutoLayout split:
- Left: `conSidebar` (64px wide, full height, vertical icon rail)
- Right: `conMainArea` (fills remaining width, vertical layout with top bar + content)

### Left Sidebar (Icon Rail)

Copy verbatim to every screen. Change only the `IconStyle` and `IconColor` of the active screen's button (`Filled` + `varTheme.accent` for active, `Outline` + `varTheme.textSecondary` for inactive).

```yaml
# LEFT SIDEBAR ICON RAIL — copy verbatim; change only IconStyle/IconColor for the active screen's button
- conSidebar:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.surface
      Width: =64
      Height: =Parent.Height
      FillPortions: =0
      LayoutDirection: =LayoutDirection.Vertical
      LayoutAlignItems: =LayoutAlignItems.Center
      LayoutJustifyContent: =LayoutJustifyContent.Start
      LayoutGap: =8
      PaddingTop: =16
      PaddingBottom: =16
      DropShadow: =DropShadow.Regular
      BorderStyle: =BorderStyle.None
    Children:
      - btnNavDirectory:
          Control: Button
          Properties:
            Layout: ='ButtonCanvas.Layout'.IconOnly
            Icon: ="PeopleCommunity"
            IconStyle: ='ButtonCanvas.IconStyle'.Filled   # [ACTIVE on Directory] change to Outline on other screens
            FontColor: =varTheme.accent                   # [ACTIVE on Directory] change to varTheme.textSecondary on other screens
            Appearance: ='ButtonCanvas.Appearance'.Transparent
            Height: =48
            Width: =48
            FillPortions: =0
            AlignInContainer: =AlignInContainer.Center
            OnSelect: =Navigate(Directory, ScreenTransition.Fade)
            AccessibleLabel: ="Directory"
            BasePaletteColor: =varTheme.accent
      - btnNavOrgChart:
          Control: Button
          Properties:
            Layout: ='ButtonCanvas.Layout'.IconOnly
            Icon: ="Organization"
            IconStyle: ='ButtonCanvas.IconStyle'.Outline  # [ACTIVE on OrgChart] change to Filled on OrgChart screen
            FontColor: =varTheme.textSecondary            # [ACTIVE on OrgChart] change to varTheme.accent on OrgChart screen
            Appearance: ='ButtonCanvas.Appearance'.Transparent
            Height: =48
            Width: =48
            FillPortions: =0
            AlignInContainer: =AlignInContainer.Center
            OnSelect: =Navigate(OrgChart, ScreenTransition.Fade)
            AccessibleLabel: ="Org Chart"
            BasePaletteColor: =varTheme.accent
      - btnNavFavorites:
          Control: Button
          Properties:
            Layout: ='ButtonCanvas.Layout'.IconOnly
            Icon: ="Star"
            IconStyle: ='ButtonCanvas.IconStyle'.Outline  # [ACTIVE on Favorites] change to Filled on Favorites screen
            FontColor: =varTheme.textSecondary            # [ACTIVE on Favorites] change to varTheme.accent on Favorites screen
            Appearance: ='ButtonCanvas.Appearance'.Transparent
            Height: =48
            Width: =48
            FillPortions: =0
            AlignInContainer: =AlignInContainer.Center
            OnSelect: =Navigate(Favorites, ScreenTransition.Fade)
            AccessibleLabel: ="Favorites"
            BasePaletteColor: =varTheme.accent
      - btnNavSettings:
          Control: Button
          Properties:
            Layout: ='ButtonCanvas.Layout'.IconOnly
            Icon: ="Settings"
            IconStyle: ='ButtonCanvas.IconStyle'.Outline  # [ACTIVE on Settings] change to Filled on Settings screen
            FontColor: =varTheme.textSecondary            # [ACTIVE on Settings] change to varTheme.accent on Settings screen
            Appearance: ='ButtonCanvas.Appearance'.Transparent
            Height: =48
            Width: =48
            FillPortions: =0
            AlignInContainer: =AlignInContainer.Center
            OnSelect: =Navigate(Settings, ScreenTransition.Fade)
            AccessibleLabel: ="Settings"
            BasePaletteColor: =varTheme.accent
```

### Top Bar

Copy verbatim to every screen. Replace `[SCREEN_TITLE]` with the screen's name. On the Directory screen, the search input is visible; on all other screens it is hidden (set `Visible: =false` on `conSearchWrap`).

```yaml
# TOP BAR — copy verbatim; replace [SCREEN_TITLE]; hide conSearchWrap on non-Directory screens
- conTopBar:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.surface
      Height: =64
      FillPortions: =0
      LayoutDirection: =LayoutDirection.Horizontal
      LayoutAlignItems: =LayoutAlignItems.Center
      LayoutJustifyContent: =LayoutJustifyContent.SpaceBetween
      PaddingLeft: =24
      PaddingRight: =16
      DropShadow: =DropShadow.Regular
      BorderStyle: =BorderStyle.None
    Children:
      - txtTopBarTitle:
          Control: ModernText
          Properties:
            Text: ="[SCREEN_TITLE]"   # e.g., ="Employee Directory" or ="Org Chart"
            Size: =20
            FontWeight: =FontWeight.Bold
            Color: =varTheme.textPrimary
            AutoHeight: =false
            Height: =64
            FillPortions: =0
            VerticalAlign: =VerticalAlign.Middle
            Fill: =RGBA(0,0,0,0)
      - conSearchWrap:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            FillPortions: =1
            Height: =44
            LayoutDirection: =LayoutDirection.Vertical
            Fill: =RGBA(0,0,0,0)
            PaddingLeft: =24
            PaddingRight: =24
            Visible: =true   # [SET TO false ON SCREENS OTHER THAN DIRECTORY]
          Children:
            - inpSearch:
                Control: ModernTextInput
                Properties:
                  Type: =TextInputType.Search
                  Placeholder: ="Search by name or title..."
                  TriggerOutput: =TriggerOutput.Keypress
                  OnChange: =Set(varSearchText, Self.Text)
                  FillPortions: =1
                  BasePaletteColor: =varTheme.accent
                  Appearance: =Appearance.Outline
                  Size: =14
                  RadiusTopLeft: =8
                  RadiusTopRight: =8
                  RadiusBottomLeft: =8
                  RadiusBottomRight: =8
      - conTopBarActions:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            FillPortions: =0
            Height: =44
            LayoutDirection: =LayoutDirection.Horizontal
            LayoutAlignItems: =LayoutAlignItems.Center
            LayoutGap: =4
            Fill: =RGBA(0,0,0,0)
          Children:
            - btnDarkModeToggle:
                Control: Button
                Properties:
                  Layout: ='ButtonCanvas.Layout'.IconOnly
                  Icon: =If(varDarkMode, "WeatherSunny", "WeatherMoon")
                  IconStyle: ='ButtonCanvas.IconStyle'.Outline
                  FontColor: =varTheme.textSecondary
                  Appearance: ='ButtonCanvas.Appearance'.Transparent
                  Height: =44
                  Width: =44
                  FillPortions: =0
                  OnSelect: |-
                    =Set(varDarkMode, !varDarkMode);
                    Set(varTheme,
                      If(varDarkMode,
                        {
                          background:    RGBA(10, 10, 15, 1),
                          surface:       RGBA(22, 22, 32, 1),
                          surfaceAlt:    RGBA(34, 34, 48, 1),
                          textPrimary:   RGBA(240, 240, 255, 1),
                          textSecondary: RGBA(140, 140, 170, 1),
                          accent:        RGBA(0, 210, 180, 1),
                          onAccent:      RGBA(10, 10, 15, 1),
                          border:        RGBA(255, 255, 255, 0.08),
                          success:       RGBA(52, 199, 89, 1),
                          error:         RGBA(255, 69, 58, 1),
                          warning:       RGBA(255, 159, 10, 1)
                        },
                        {
                          background:    RGBA(245, 245, 250, 1),
                          surface:       RGBA(255, 255, 255, 1),
                          surfaceAlt:    RGBA(235, 235, 245, 1),
                          textPrimary:   RGBA(18, 18, 30, 1),
                          textSecondary: RGBA(90, 90, 120, 1),
                          accent:        RGBA(0, 160, 140, 1),
                          onAccent:      RGBA(255, 255, 255, 1),
                          border:        RGBA(0, 0, 0, 0.08),
                          success:       RGBA(40, 167, 69, 1),
                          error:         RGBA(220, 53, 69, 1),
                          warning:       RGBA(255, 140, 0, 1)
                        }
                      )
                    )
                  AccessibleLabel: =If(varDarkMode, "Switch to light mode", "Switch to dark mode")
                  BasePaletteColor: =varTheme.accent
```

### Root Screen Container Pattern

Every screen file uses this outermost wrapper. The screen `Fill` is set at the screen level, and the root container is a horizontal AutoLayout split between sidebar and main area.

```yaml
Screens:
  [ScreenName]:
    Properties:
      Fill: =varTheme.background
    Children:
      - conRoot:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Width: =Parent.Width
            Height: =Parent.Height
            LayoutDirection: =LayoutDirection.Horizontal
            LayoutAlignItems: =LayoutAlignItems.Stretch
            LayoutGap: =0
            Fill: =RGBA(0,0,0,0)
            BorderStyle: =BorderStyle.None
          Children:
            # [INSERT conSidebar here — from Shared Component YAML]
            - conMainArea:
                Control: GroupContainer
                Variant: AutoLayout
                Properties:
                  FillPortions: =1
                  LayoutDirection: =LayoutDirection.Vertical
                  LayoutAlignItems: =LayoutAlignItems.Stretch
                  LayoutGap: =0
                  Fill: =RGBA(0,0,0,0)
                  BorderStyle: =BorderStyle.None
                Children:
                  # [INSERT conTopBar here — from Shared Component YAML]
                  # [INSERT screen-specific content container here]
```

## Per-Screen Specifications

### Directory

- **File:** Directory.pa.yaml
- **Purpose:** Main employee browse screen. Data-dense multi-column card grid, live search, department dropdown filter, total count badge.
- **Layout:** Root horizontal split (sidebar + main area). Main area: vertical AutoLayout. Top bar with search visible. Content: vertical AutoLayout with filter bar row, then scrollable card grid.
- **Key Controls:**
  - `conFilterBar` (horizontal GroupContainer): contains department `ModernDropdown` (wrapped in `conDeptWrap` for height control) and employee count `ModernText`
  - `conCardGrid` (GridLayout `GroupContainer`): `LayoutGridColumns: =3`, `LayoutGridColumnMinWidth: =280`, `LayoutGap: =16`, `FillPortions: =1`, `LayoutOverflowY: =LayoutOverflow.Scroll` — contains a `Gallery` with `Variant: Vertical` that holds `ModernCard` items
  - **Alternative card grid approach (simpler):** `Gallery` with `Variant: Vertical`, `TemplateSize: =220` where each template is a horizontal `GroupContainer` containing three `ModernCard` controls side by side — OR use a single `Gallery` with `Variant: Horizontal`, `TemplateSize: =300`, `ShowNavigation: =false` that wraps. The most reliable approach: use a `Gallery` `Variant: Vertical` with a wide `TemplateSize` (e.g., 200px) and inside each template, put a single `ModernCard` at full width. Rely on the content area's `LayoutGridColumns` for multi-column.
  - **Recommended final approach:** Place a `GroupContainer` with `Variant: GridLayout`, `LayoutGridColumns: =3`, `LayoutGridColumnMinWidth: =280`, `LayoutGap: =16` directly in the content area (NOT inside a Gallery). Inside this GridLayout container, iterate using a `Gallery` won't work for grid — instead, the GridLayout auto-arranges its direct children. Since dynamic data requires Gallery, use a `Gallery` with `Variant: Vertical` and `FillPortions: =1`, and inside each template row, use a full-width `ModernCard`. The multi-column effect is achieved by setting `TemplateSize: =160` (card height) and making the Gallery wide, which renders one card per row. For a TRUE multi-column grid with dynamic data, the pattern is: Gallery `Variant: Horizontal` with `TemplateSize: =320` (card width) — each template is a single ModernCard — and wrap the gallery in a scrollable Vertical container with `LayoutWrap: =true` if supported, OR simply use a wider vertical gallery with template width = full content area (showing 1 per row, dense list style). Given desktop context and the desire for multi-column, **use a Gallery `Variant: Vertical` with each template containing a `GroupContainer` with `Variant: AutoLayout`, `LayoutDirection: Horizontal`, showing employee info in a wide dense row layout (Avatar + Name/Title/Dept + email + favorite button)** — this is more data-dense and reliable than a card grid.
  - `galDirectory` (Gallery, Variant: Vertical): `Items: =Filter(colEmployees, (varSearchText="" || StartsWith(FullName,varSearchText) || StartsWith(Title,varSearchText)), (varDeptFilter="All" || Department=varDeptFilter))`, `TemplateSize: =72`, `TemplatePadding: =0`, `FillPortions: =1`
  - Template row contents:
    - `conRow` (horizontal AutoLayout GroupContainer, `Height: =68`, `PaddingLeft: =24`, `PaddingRight: =24`, `LayoutAlignItems: =LayoutAlignItems.Center`, `LayoutGap: =16`, `Fill: =RGBA(0,0,0,0)`)
      - `avatarEmp` (Avatar, `Width: =40`, `Height: =40`, `Name: =ThisItem.FullName`, `Appearance: =Avatar.Appearance.Colorful`, `Shape: =Avatar.Shape.Circular`, `Badge: =Avatar.Badge.None`, `FillPortions: =0`)
      - `conEmpInfo` (vertical AutoLayout, `FillPortions: =1`, `LayoutGap: =2`)
        - `txtEmpName` (ModernText, `Text: =ThisItem.FullName`, `Size: =15`, `FontWeight: =FontWeight.Semibold`, `Color: =varTheme.textPrimary`, `AutoHeight: =false`, `Height: =22`, `Wrap: =false`)
        - `txtEmpTitle` (ModernText, `Text: =ThisItem.Title & " · " & ThisItem.Department`, `Size: =12`, `Color: =varTheme.textSecondary`, `AutoHeight: =false`, `Height: =18`, `Wrap: =false`)
      - `txtEmpEmail` (ModernText, `Text: =ThisItem.Email`, `Size: =12`, `Color: =varTheme.textSecondary`, `Width: =220`, `FillPortions: =0`, `AutoHeight: =false`, `Height: =18`, `Wrap: =false`)
      - `btnFavRow` (Button, `Layout: ='ButtonCanvas.Layout'.IconOnly`, `Icon: =If(ThisItem.IsFavorite, "StarFilled", "Star")`, `FontColor: =If(ThisItem.IsFavorite, varTheme.accent, varTheme.textSecondary)`, `Appearance: ='ButtonCanvas.Appearance'.Transparent`, `Height: =44`, `Width: =44`, `FillPortions: =0`, `OnSelect: =If(ThisItem.IsFavorite, Patch(colEmployees,ThisItem,{IsFavorite:false});RemoveIf(colFavorites,ID=ThisItem.ID), Patch(colEmployees,ThisItem,{IsFavorite:true});Collect(colFavorites,ThisItem))`)
      - `btnViewProfile` (Button, `Layout: ='ButtonCanvas.Layout'.IconOnly`, `Icon: ="ChevronRight"`, `FontColor: =varTheme.textSecondary`, `Appearance: ='ButtonCanvas.Appearance'.Transparent`, `Height: =44`, `Width: =44`, `FillPortions: =0`, `OnSelect: =Set(varSelectedEmployee, ThisItem); Navigate(Profile, ScreenTransition.Cover)`)
    - `recRowSep` (Rectangle, `Height: =1`, `Fill: =varTheme.border`, `Width: =Parent.Width`, `FillPortions: =0`)
  - Empty state sibling (when gallery is empty):
    - `conEmptyDir` (vertical AutoLayout, `FillPortions: =1`, `Visible: =CountRows(galDirectory.AllItems)=0`, `LayoutAlignItems: =LayoutAlignItems.Center`, `LayoutJustifyContent: =LayoutJustifyContent.Center`, `LayoutGap: =12`)
      - Icon button (transparent, `Icon: ="PeopleSearch"`, 56x56)
      - `txtEmptyH` (ModernText, `Text: ="No employees found"`, `Size: =16`, `FontWeight: =FontWeight.Semibold`)
      - `txtEmptySub` (ModernText, `Text: ="Try adjusting your search or filter"`, `Size: =13`)
  - `galDirectory` must have `Visible: =CountRows(galDirectory.AllItems) > 0`
- **Shared Components:** Left Sidebar (Directory tab active: `IconStyle: Filled`, `FontColor: =varTheme.accent`); Top Bar (title = "Employee Directory", `conSearchWrap` visible)
- **Data Binding:** `colEmployees`, `varSearchText`, `varDeptFilter`, `colDepartments`
- **Navigation:** Row click navigates to Profile (`Navigate(Profile, ScreenTransition.Cover)`)
- **State:** `OnVisible: =Set(varSearchText, ""); Set(varDeptFilter, "All")` to reset filters on screen load
- **Theme usage:** Screen `Fill: =varTheme.background`, all text uses `varTheme.textPrimary`/`textSecondary`, separator `varTheme.border`, accent on active favorite star

### Profile

- **File:** Profile.pa.yaml
- **Purpose:** Detailed employee profile — large avatar, name, title, contact actions, bio, skills as badges, reporting manager card, reporting direct reports list.
- **Layout:** Root horizontal split (sidebar + main area). Main area: vertical AutoLayout. Top bar (no search, back button instead of title). Content: two-column horizontal layout — left column (320px fixed) for the "profile card" hero section, right column (fills remaining) for bio, skills, and manager/reports sections. Both columns are scrollable vertically.
- **Key Controls:**
  - Back button in top bar: `Button`, `Layout: ='ButtonCanvas.Layout'.IconBefore`, `Icon: ="ArrowLeft"`, `Text: ="Back"`, `OnSelect: =Navigate(Directory, ScreenTransition.UnCover)`
  - Left profile column (`conProfileCard`, vertical AutoLayout, `Width: =320`, `FillPortions: =0`, `PaddingTop: =32`, `PaddingLeft: =24`, `PaddingRight: =24`, `PaddingBottom: =24`, `LayoutGap: =16`, `Fill: =varTheme.surface`, `LayoutAlignItems: =LayoutAlignItems.Center`):
    - `avatarProfile` (Avatar, `Width: =96`, `Height: =96`, `Name: =varSelectedEmployee.FullName`, `Appearance: =Avatar.Appearance.Colorful`, `Shape: =Avatar.Shape.Circular`, `Badge: =Avatar.Badge.None`)
    - `txtProfileName` (ModernText, `Text: =varSelectedEmployee.FullName`, `Size: =22`, `FontWeight: =FontWeight.Bold`, `Color: =varTheme.textPrimary`, `Align: =Align.Center`, `AutoHeight: =true`)
    - `txtProfileTitle` (ModernText, `Text: =varSelectedEmployee.Title`, `Size: =14`, `Color: =varTheme.textSecondary`, `Align: =Align.Center`, `AutoHeight: =true`)
    - `badgeDept` (Badge, `Content: =varSelectedEmployee.Department`, `Appearance: =BadgeCanvas.Appearance.Tint`, `ThemeColor: =BadgeCanvas.ThemeColor.Brand`, `Shape: =BadgeCanvas.Shape.Rounded`)
    - Separator (Rectangle, `Height: =1`, `Fill: =varTheme.border`, `Width: =Parent.Width`)
    - Contact action buttons row (horizontal GroupContainer, `LayoutGap: =8`):
      - `btnEmail` (Button, `Layout: ='ButtonCanvas.Layout'.IconBefore`, `Icon: ="Mail"`, `Text: ="Email"`, `Appearance: ='ButtonCanvas.Appearance'.Primary`, `BasePaletteColor: =varTheme.accent`, `FontColor: =varTheme.onAccent`, `Height: =44`, `OnSelect: =Launch("mailto:" & varSelectedEmployee.Email)`)
      - `btnPhone` (Button, `Layout: ='ButtonCanvas.Layout'.IconBefore`, `Icon: ="Call"`, `Text: ="Call"`, `Appearance: ='ButtonCanvas.Appearance'.Outline`, `BasePaletteColor: =varTheme.accent`, `FontColor: =varTheme.accent`, `Height: =44`, `OnSelect: =Launch("tel:" & varSelectedEmployee.Phone)`)
    - `btnFavoriteProfile` (Button, `Layout: ='ButtonCanvas.Layout'.IconBefore`, `Icon: =If(varSelectedEmployee.IsFavorite,"StarFilled","Star")`, `Text: =If(varSelectedEmployee.IsFavorite,"Saved","Save")`, `Appearance: ='ButtonCanvas.Appearance'.Subtle`, `FontColor: =If(varSelectedEmployee.IsFavorite,varTheme.accent,varTheme.textSecondary)`, `Height: =44`, `Width: =Parent.Width`, `OnSelect: =If(varSelectedEmployee.IsFavorite, Patch(colEmployees,varSelectedEmployee,{IsFavorite:false});Set(varSelectedEmployee,LookUp(colEmployees,ID=varSelectedEmployee.ID));RemoveIf(colFavorites,ID=varSelectedEmployee.ID), Patch(colEmployees,varSelectedEmployee,{IsFavorite:true});Set(varSelectedEmployee,LookUp(colEmployees,ID=varSelectedEmployee.ID));Collect(colFavorites,varSelectedEmployee))`)
  - Right detail column (`conDetailCol`, vertical AutoLayout, `FillPortions: =1`, `PaddingTop: =32`, `PaddingLeft: =32`, `PaddingRight: =32`, `PaddingBottom: =32`, `LayoutGap: =24`, `LayoutOverflowY: =LayoutOverflow.Scroll`, `Fill: =RGBA(0,0,0,0)`):
    - Bio section:
      - `txtBioLabel` (ModernText, `Text: ="About"`, `Size: =18`, `FontWeight: =FontWeight.Semibold`, `Color: =varTheme.textPrimary`)
      - `txtBioText` (ModernText, `Text: =varSelectedEmployee.Bio`, `Size: =14`, `Color: =varTheme.textSecondary`, `AutoHeight: =true`, `Wrap: =true`)
    - Skills section:
      - `txtSkillsLabel` (ModernText, `Text: ="Skills"`, `Size: =18`, `FontWeight: =FontWeight.Semibold`, `Color: =varTheme.textPrimary`)
      - Skills displayed as a horizontal wrapping row of `Badge` controls — since badges can't be dynamically generated in YAML, use a single `ModernText` for the skills string: `Text: =Substitute(varSelectedEmployee.Skills, ", ", "  ·  ")`, `Size: =13`, `Color: =varTheme.accent`
    - Contact info section:
      - `txtContactLabel` (ModernText, `Text: ="Contact"`, `Size: =18`, `FontWeight: =FontWeight.Semibold`)
      - `conContactRow1` (horizontal GroupContainer, `LayoutGap: =12`): email icon button + `txtEmail` (ModernText, `Text: =varSelectedEmployee.Email`)
      - `conContactRow2` (horizontal GroupContainer, `LayoutGap: =12`): phone icon button + `txtPhone` (ModernText, `Text: =varSelectedEmployee.Phone`)
    - Reporting manager section (visible only when ManagerID > 0):
      - `txtManagerLabel` (ModernText, `Text: ="Reports To"`, `Size: =18`, `FontWeight: =FontWeight.Semibold`)
      - `conManagerCard` (horizontal AutoLayout GroupContainer, `Fill: =varTheme.surface`, `PaddingLeft: =16`, `PaddingRight: =16`, `PaddingTop: =12`, `PaddingBottom: =12`, `LayoutGap: =16`, `LayoutAlignItems: =LayoutAlignItems.Center`, `RadiusBottomLeft: =12`, `RadiusBottomRight: =12`, `RadiusTopLeft: =12`, `RadiusTopRight: =12`, `DropShadow: =DropShadow.Semilight`, `Visible: =varSelectedEmployee.ManagerID > 0`):
        - `avatarMgr` (Avatar, `Width: =44`, `Height: =44`, `Name: =LookUp(colEmployees,ID=varSelectedEmployee.ManagerID).FullName`, `Appearance: =Avatar.Appearance.Colorful`)
        - `conMgrInfo` (vertical AutoLayout, `FillPortions: =1`, `LayoutGap: =2`):
          - `txtMgrName` (ModernText, `Text: =LookUp(colEmployees,ID=varSelectedEmployee.ManagerID).FullName`, `Size: =15`, `FontWeight: =FontWeight.Semibold`, `Color: =varTheme.textPrimary`)
          - `txtMgrTitle` (ModernText, `Text: =LookUp(colEmployees,ID=varSelectedEmployee.ManagerID).Title`, `Size: =12`, `Color: =varTheme.textSecondary`)
        - `btnViewManager` (Button, `Layout: ='ButtonCanvas.Layout'.IconOnly`, `Icon: ="ChevronRight"`, `Appearance: ='ButtonCanvas.Appearance'.Transparent`, `Height: =44`, `Width: =44`, `FontColor: =varTheme.textSecondary`, `OnSelect: =Set(varSelectedEmployee, LookUp(colEmployees, ID=varSelectedEmployee.ManagerID))`)
    - Direct reports section (visible only when any employee has this person as manager):
      - `txtReportsLabel` (ModernText, `Text: ="Direct Reports (" & CountRows(Filter(colEmployees,ManagerID=varSelectedEmployee.ID)) & ")"`, `Size: =18`, `FontWeight: =FontWeight.Semibold`, `Visible: =CountRows(Filter(colEmployees,ManagerID=varSelectedEmployee.ID))>0`)
      - `galDirectReports` (Gallery, `Variant: Vertical`, `Items: =Filter(colEmployees,ManagerID=varSelectedEmployee.ID)`, `TemplateSize: =60`, `FillPortions: =0`, `Height: =CountRows(galDirectReports.AllItems)*galDirectReports.TemplateHeight`, `Visible: =CountRows(Filter(colEmployees,ManagerID=varSelectedEmployee.ID))>0`):
        - Template: horizontal GroupContainer with `avatarReport` (Avatar 36x36) + `conReportInfo` (name + title) + chevron button to navigate to that employee's profile
- **Shared Components:** Left Sidebar (no tab is "active" — Profile is a drill-down, so all sidebar icons use inactive state `Outline` + `textSecondary`); Top Bar (title replaced by back button, `conSearchWrap` visible = false, back button replaces `txtTopBarTitle`)
- **Data Binding:** `varSelectedEmployee` (Record from `colEmployees`), `colEmployees` for manager/reports lookups
- **Navigation:** Back button → `Navigate(Directory, ScreenTransition.UnCover)`. Manager card chevron → `Set(varSelectedEmployee, LookUp(...)); Navigate(Profile, ScreenTransition.None)`. Report row → same pattern.
- **State:** No `OnVisible` state changes (varSelectedEmployee is set by the calling screen before navigating here)
- **Theme usage:** Screen `Fill: =varTheme.background`, left column `Fill: =varTheme.surface`, all labels use `varTheme.textPrimary`/`textSecondary`, accent button uses `varTheme.onAccent` for text

### OrgChart

- **File:** OrgChart.pa.yaml
- **Purpose:** Visual hierarchy tree. Shows all employees grouped by their manager level. Top-level executives at the top, then their direct reports, rendered as a scrollable tree using nested GroupContainers.
- **Layout:** Root horizontal split (sidebar + main area). Main area: vertical AutoLayout. Top bar (no search, visible=false). Content: a single scrollable container (`conOrgContent`, `FillPortions: =1`, `LayoutOverflowY: =LayoutOverflow.Scroll`, `LayoutOverflowX: =LayoutOverflow.Scroll`, `PaddingTop: =32`, `PaddingLeft: =32`, `PaddingRight: =32`, `PaddingBottom: =32`).
- **Key Controls:**
  Since Canvas Apps cannot dynamically render a recursive tree, the org chart is a **static visual layout** using a pre-structured Gallery approach:
  - `txtOrgTitle` (ModernText, "Organizational Chart", 24px Bold)
  - `txtOrgSubtitle` (ModernText, "Visual hierarchy across all departments", 14px, textSecondary)
  - For each top-level person (ManagerID = 0), render an "executive node" card, then below it a horizontal row of their direct reports. Structure using nested GroupContainers:
    - `conOrgTree` (vertical AutoLayout, `LayoutGap: =32`, `FillPortions: =0`):
      - For each executive (ManagerID = 0) — use a Gallery to iterate:
        - `galExecs` (Gallery, `Variant: Vertical`, `Items: =Filter(colEmployees, ManagerID=0)`, `TemplateSize: =260`, `TemplatePadding: =0`, `FillPortions: =0`, `Height: =CountRows(galExecs.AllItems)*galExecs.TemplateHeight`):
          - Template contains:
            - `conExecNode` (vertical AutoLayout, `LayoutGap: =16`):
              - `conExecCard` (horizontal AutoLayout GroupContainer, `Fill: =varTheme.surface`, `PaddingLeft: =20`, `PaddingRight: =20`, `PaddingTop: =16`, `PaddingBottom: =16`, `LayoutGap: =16`, `LayoutAlignItems: =LayoutAlignItems.Center`, `RadiusBottomLeft: =12`, `RadiusBottomRight: =12`, `RadiusTopLeft: =12`, `RadiusTopRight: =12`, `DropShadow: =DropShadow.Semilight`, `Width: =300`):
                - `avatarExec` (Avatar, 56x56, `Name: =ThisItem.FullName`, `Appearance: =Avatar.Appearance.Colorful`)
                - `conExecInfo` (vertical, `FillPortions: =1`):
                  - `txtExecName` (ModernText, `Text: =ThisItem.FullName`, 16px Semibold)
                  - `txtExecTitle` (ModernText, `Text: =ThisItem.Title`, 12px textSecondary)
                  - `badgeExecDept` (Badge, `Content: =ThisItem.Department`, Tint, Rounded)
                - `btnExecView` (Button, IconOnly, `Icon: ="ChevronRight"`, Transparent, 44x44, `OnSelect: =Set(varSelectedEmployee, ThisItem); Navigate(Profile, ScreenTransition.Cover)`)
              - Connector line (Rectangle, `Height: =2`, `Width: =2`, `Fill: =varTheme.accent` — decorative vertical line)
              - `galDirects` (Gallery, `Variant: Horizontal`, `Items: =Filter(colEmployees, ManagerID=ThisItem.ID)`, `TemplateSize: =240`, `TemplatePadding: =8`, `Height: =120`):
                - Template: compact employee mini-card (vertical AutoLayout, `Fill: =varTheme.surfaceAlt`, `RadiusBottomLeft: =8`, etc., PaddingAll=12):
                  - `avatarDirect` (Avatar, 36x36)
                  - `txtDirectName` (ModernText, 13px Semibold)
                  - `txtDirectTitle` (ModernText, 11px textSecondary, wrap false)
                  - Transparent rectangle overlay for click: `OnSelect: =Set(varSelectedEmployee, ThisItem); Navigate(Profile, ScreenTransition.Cover)`
- **Shared Components:** Left Sidebar (OrgChart tab active: `btnNavOrgChart` gets `IconStyle: Filled`, `FontColor: =varTheme.accent`); Top Bar (title = "Org Chart", `conSearchWrap` visible = false)
- **Data Binding:** `colEmployees` — `Filter(colEmployees, ManagerID=0)` for top-level, `Filter(colEmployees, ManagerID=ThisItem.ID)` for nested reports
- **Navigation:** Each employee card navigates to Profile
- **State:** No OnVisible state changes
- **Theme usage:** Screen `Fill: =varTheme.background`, exec card `Fill: =varTheme.surface`, direct reports mini-card `Fill: =varTheme.surfaceAlt`, connector line `Fill: =varTheme.accent`

### Favorites

- **File:** Favorites.pa.yaml
- **Purpose:** Bookmarked colleagues for fast access. Same dense list layout as Directory but filtered to `colFavorites`. No search or filter bar — the list is intentionally short.
- **Layout:** Root horizontal split (sidebar + main area). Main area: vertical AutoLayout. Top bar (no search). Content: employee list + empty state.
- **Key Controls:**
  - `txtFavHeadline` (ModernText, `Text: ="Saved Contacts"`, 20px Bold, in content area)
  - `txtFavCount` (ModernText, `Text: =CountRows(colFavorites) & " colleagues saved"`, 13px textSecondary)
  - `galFavorites` (Gallery, `Variant: Vertical`, `Items: =colFavorites`, `TemplateSize: =72`, `TemplatePadding: =0`, `FillPortions: =1`, `Visible: =CountRows(colFavorites)>0`):
    - Template: identical row structure to `galDirectory` template (Avatar + Name/Title + email + unfavorite button + chevron)
    - `btnUnfavRow` (Button, IconOnly, `Icon: ="StarFilled"`, `FontColor: =varTheme.accent`, Transparent 44x44, `OnSelect: =Patch(colEmployees,ThisItem,{IsFavorite:false}); RemoveIf(colFavorites, ID=ThisItem.ID)`)
    - `btnViewFav` (Button, IconOnly, `Icon: ="ChevronRight"`, Transparent 44x44, `OnSelect: =Set(varSelectedEmployee, ThisItem); Navigate(Profile, ScreenTransition.Cover)`)
    - Row separator (Rectangle, Height=1, `Fill: =varTheme.border`)
  - Empty state (when `colFavorites` is empty):
    - `conEmptyFav` (vertical AutoLayout, `FillPortions: =1`, `Visible: =CountRows(colFavorites)=0`, centered):
      - Icon button (transparent, `Icon: ="Star"`, 56x56, `FontColor: =varTheme.textSecondary`)
      - `txtEmptyFavH` (ModernText, `Text: ="No saved contacts yet"`, 16px Semibold)
      - `txtEmptyFavSub` (ModernText, `Text: ="Tap the star icon on any employee to save them here"`, 13px textSecondary)
- **Shared Components:** Left Sidebar (Favorites tab active: `btnNavFavorites` gets `IconStyle: Filled`, `FontColor: =varTheme.accent`); Top Bar (title = "Favorites", `conSearchWrap` visible = false)
- **Data Binding:** `colFavorites` (pre-filtered collection), `colEmployees` (for Patch operations)
- **Navigation:** Row chevron → `Set(varSelectedEmployee, ThisItem); Navigate(Profile, ScreenTransition.Cover)`
- **State:** `OnVisible: =ClearCollect(colFavorites, Filter(colEmployees, IsFavorite=true))` — refresh favorites from the source collection on each visit
- **Theme usage:** Same as Directory — `Fill: =varTheme.background`, accent on filled star icons

### Settings

- **File:** Settings.pa.yaml
- **Purpose:** User preference panel. Exposes the dark/light mode toggle in a full-screen view. Shows app version info.
- **Layout:** Root horizontal split (sidebar + main area). Main area: vertical AutoLayout. Top bar (no search). Content: single column, left-aligned settings list.
- **Key Controls:**
  - `txtSettingsHeader` (ModernText, `Text: ="Settings"`, 28px Bold, `Color: =varTheme.textPrimary`, `PaddingBottom: =8`)
  - Appearance section card (`conAppearanceCard`, vertical AutoLayout GroupContainer, `Fill: =varTheme.surface`, `PaddingLeft: =24`, `PaddingRight: =24`, `PaddingTop: =20`, `PaddingBottom: =20`, `LayoutGap: =16`, `RadiusBottomLeft: =12`, `RadiusBottomRight: =12`, `RadiusTopLeft: =12`, `RadiusTopRight: =12`, `DropShadow: =DropShadow.Semilight`):
    - `txtAppearanceLabel` (ModernText, `Text: ="Appearance"`, 16px Semibold, textPrimary)
    - Dark mode toggle row (horizontal AutoLayout GroupContainer, `LayoutJustifyContent: =LayoutJustifyContent.SpaceBetween`, `LayoutAlignItems: =LayoutAlignItems.Center`):
      - Left: vertical GroupContainer:
        - `txtDarkModeLabel` (ModernText, `Text: ="Dark Mode"`, 14px Normal, textPrimary)
        - `txtDarkModeDesc` (ModernText, `Text: ="Use dark background and light text"`, 12px Normal, textSecondary)
      - Right: `togDarkMode` (Toggle, `Checked: =varDarkMode`, `Label: =""`, `Height: =44`, `Width: =80`, `BasePaletteColor: =varTheme.accent`, `OnCheck: =Set(varDarkMode,true); Set(varTheme, {background:RGBA(10,10,15,1), surface:RGBA(22,22,32,1), surfaceAlt:RGBA(34,34,48,1), textPrimary:RGBA(240,240,255,1), textSecondary:RGBA(140,140,170,1), accent:RGBA(0,210,180,1), onAccent:RGBA(10,10,15,1), border:RGBA(255,255,255,0.08), success:RGBA(52,199,89,1), error:RGBA(255,69,58,1), warning:RGBA(255,159,10,1)})`, `OnUncheck: =Set(varDarkMode,false); Set(varTheme, {background:RGBA(245,245,250,1), surface:RGBA(255,255,255,1), surfaceAlt:RGBA(235,235,245,1), textPrimary:RGBA(18,18,30,1), textSecondary:RGBA(90,90,120,1), accent:RGBA(0,160,140,1), onAccent:RGBA(255,255,255,1), border:RGBA(0,0,0,0.08), success:RGBA(40,167,69,1), error:RGBA(220,53,69,1), warning:RGBA(255,140,0,1)})`)
  - About section card (`conAboutCard`, same styling as appearance card):
    - `txtAboutLabel` (ModernText, "About", 16px Semibold)
    - `txtAppName` (ModernText, "Employee Directory", 14px Normal, textPrimary)
    - `txtAppVersion` (ModernText, "Version 1.0", 12px Normal, textSecondary)
    - `txtAppBuilt` (ModernText, "Built with Power Apps Canvas", 12px Normal, textSecondary)
- **Shared Components:** Left Sidebar (Settings tab active: `btnNavSettings` gets `IconStyle: Filled`, `FontColor: =varTheme.accent`); Top Bar (title = "Settings", `conSearchWrap` visible = false)
- **Data Binding:** `varDarkMode` (Boolean), `varTheme` (Record)
- **Navigation:** Sidebar navigation to other screens
- **State:** No `OnVisible` state changes; `varDarkMode` and `varTheme` are already initialized in `App.OnStart`
- **Theme usage:** Screen `Fill: =varTheme.background`, settings cards `Fill: =varTheme.surface`, toggle accent `varTheme.accent`

## TechnicalGuide Key Conventions

Screen builders must follow these YAML rules exactly when writing `.pa.yaml` files:

### Formula Prefix

Every property value that is a formula must begin with `=`:
```yaml
Text: =varSelectedEmployee.FullName
Fill: =varTheme.background
```

### Multi-Line Formulas

Use `|-` block scalar. The `=` goes on the FIRST content line:
```yaml
OnSelect: |-
  =Set(varSelectedEmployee, ThisItem);
  Navigate(Profile, ScreenTransition.Cover)
```

### String Quoting

If a plain value contains `: ` (colon + space), wrap in quotes:
```yaml
# WRONG
HintText: =Note: this is required
# RIGHT
HintText: ="Note: this is required"
```

### Record Literal Quoting (CRITICAL)

Record literals inside YAML values MUST use quoted YAML strings because `Key:` is parsed as a YAML mapping otherwise:
```yaml
# WRONG
Default: ={Value: "Directory"}

# RIGHT (single quotes around entire value)
Default: '={Value: "Directory"}'
```

### Enum Escaping

Enum names containing dots or spaces must be escaped with single quotes:
```yaml
Appearance: ='ButtonCanvas.Appearance'.Transparent
Layout: ='ButtonCanvas.Layout'.IconOnly
IconStyle: ='ButtonCanvas.IconStyle'.Filled
LabelPosition: =Toggle.LabelPosition.Before    # no dot in name, no escaping needed
Shape: =Avatar.Shape.Circular                   # no dot in name, no escaping needed
Appearance: =BadgeCanvas.Appearance.Tint        # no dot in name, no escaping needed
ProgressColor: =Progress.ProgressColor.Brand    # no dot in name, no escaping needed
```

### AutoLayout Container Rules

1. Root screen container MUST have `Width: =Parent.Width`, `Height: =Parent.Height`, and `LayoutAlignItems: =LayoutAlignItems.Stretch`
2. Fixed-height children (nav/top bars) MUST have explicit `Height` AND `FillPortions: =0`
3. Scrollable content area MUST have `FillPortions: =1`
4. Children of a vertical AutoLayout collapse to content width without either `Width: =Parent.Width` on the child OR `LayoutAlignItems: =LayoutAlignItems.Stretch` on the parent
5. Do NOT mix ManualLayout inside AutoLayout containers

### ModernCombobox Height

`ModernCombobox` does NOT reliably respect `Height`. Always wrap it:
```yaml
- conDeptWrap:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Height: =44
      FillPortions: =0
      LayoutDirection: =LayoutDirection.Vertical
      Fill: =RGBA(0,0,0,0)
    Children:
      - cmbDepartment:
          Control: ModernCombobox
          Properties:
            FillPortions: =1
            Items: =colDepartments
```

### Gallery Empty State Pattern

Gallery and its empty state sibling MUST share the same `FillPortions: =1` slot — only ONE is visible at a time:
```yaml
- galDirectory:
    Control: Gallery
    Properties:
      FillPortions: =1
      Visible: =CountRows(galDirectory.AllItems) > 0
      ...
- conEmptyDir:
    Control: GroupContainer
    Properties:
      FillPortions: =1    # MUST be 1, not 0
      Visible: =CountRows(galDirectory.AllItems) = 0
      ...
```

### Navigation Transitions

| Situation | Transition |
|-----------|-----------|
| Between top-level sections (sidebar nav) | `ScreenTransition.Fade` |
| Drill down to detail (list → Profile) | `ScreenTransition.Cover` |
| Back from detail | `ScreenTransition.UnCover` |
| Navigating to the already-active screen | `ScreenTransition.None` |

### Colors — Always via varTheme

Never hardcode RGBA values in screen YAML. All colors must reference `varTheme`:
```yaml
Fill: =varTheme.background       # screen/page background
Fill: =varTheme.surface          # card and panel surfaces
Fill: =varTheme.surfaceAlt       # nested cards, alternate rows
Color: =varTheme.textPrimary     # primary text (on ModernText)
Color: =varTheme.textSecondary   # secondary/metadata text
FontColor: =varTheme.textPrimary # primary text (on Avatar, Button, Badge)
FontColor: =varTheme.accent      # active nav icons, highlighted elements
FontColor: =varTheme.onAccent    # text ON accent-filled backgrounds (Primary buttons)
Fill: =varTheme.border           # separator rectangles (Height=1)
```

### Spacing Scale (4px base — use only these values)

| Token | Value |
|-------|-------|
| xs | 4 |
| sm | 8 |
| md | 16 |
| lg | 24 |
| xl | 32 |
| xxl | 48 |

Never use 6, 10, 14, 18, 20, or other arbitrary values.

### Active Sidebar Nav State

The sidebar button for the CURRENT screen uses:
- `IconStyle: ='ButtonCanvas.IconStyle'.Filled`
- `FontColor: =varTheme.accent`

All other sidebar buttons use:
- `IconStyle: ='ButtonCanvas.IconStyle'.Outline`
- `FontColor: =varTheme.textSecondary`

This must be applied consistently on every screen.

### Screen File Structure

Each screen file must follow this exact top-level structure:
```yaml
Screens:
  [ScreenName]:
    Properties:
      Fill: =varTheme.background
      OnVisible: |-   # optional; only if state initialization is needed
        =Set(...)
    Children:
      - conRoot:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Width: =Parent.Width
            Height: =Parent.Height
            LayoutDirection: =LayoutDirection.Horizontal
            LayoutAlignItems: =LayoutAlignItems.Stretch
            LayoutGap: =0
            Fill: =RGBA(0,0,0,0)
            BorderStyle: =BorderStyle.None
          Children:
            # conSidebar (from Shared Component YAML)
            # conMainArea (vertical, FillPortions=1)
            #   conTopBar (from Shared Component YAML, Height=64, FillPortions=0)
            #   conContent (FillPortions=1, screen-specific content)
```
