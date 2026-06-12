# Canvas App Plan

## Mode
CREATE

## App Requirements
A grocery list app where the user adds items to a list and checks them off to dismiss them.
Each list item has a detail page where the user can add photos and/or a description. The app
has a dark-mode toggle. Light mode: mostly white with green and orange accents. Dark mode:
dark olive background with orange and white accents. Target: tablet, touch-friendly, medium
density, responsive AutoLayout.

## Working Directory
/Users/benpham/Projects/CanvasPluginTest/power-platform-skills/grocery-list

## Discovery Summary
- Controls available: 122 — notable for this app: `ModernTextInput`, `Button`, `Toggle`,
  `CheckBox`, `Gallery`, `ModernText`, `GroupContainer`, `Image`, `AddMedia` (the photo
  upload/capture control). Confirmed control names below.
- Data sources: none connected — app uses local mock collections seeded in `App.OnStart`.
- Connectors: none connected.

### Confirmed control names (per list_controls)
- The checkbox control is named **`CheckBox`** (capital B). There is no `ModernCheckBox`;
  the modern Fluent V9 checkbox IS `CheckBox` (Family: FluentV9). The Classic one is
  `Classic/CheckBox`. **Use `CheckBox`.**
- The photo-capture / upload control is named **`AddMedia`** (Family: Classic). It renders an
  "add picture" button and exposes the chosen image on its **`Media`** output property and a
  **`OnChange`** event. There is no control literally named "AddMediaButton" — the control is
  `AddMedia`. **Use `AddMedia`.**

## Data Source Schemas
No connected data sources. The app uses three local collections plus two global variables,
all defined in `App.OnStart` (already written to `App.pa.yaml`). Schema for reference:

### colGroceries (local collection)
| Column | Power Fx type | Notes |
|--------|---------------|-------|
| Id | Number | Stable per-item id; used to key photos |
| Name | Text | Item name |
| Done | Boolean | true once checked off; filtered out of the active list |
| Description | Text | Free-text notes edited on the detail screen |

Seeded with: Milk, Eggs, Bread, Apples — all `Done: false`, `Description: ""`.

### colPhotos (local collection)
| Column | Power Fx type | Notes |
|--------|---------------|-------|
| Id | Number | Photo id |
| ItemId | Number | Foreign key to `colGroceries.Id` |
| Image | Image/Text | Image data URI captured from `AddMedia.Media` |

Starts empty (`Clear(colPhotos)` in OnStart).

## API Details
No connectors used.

## Screens
| Screen | File | Purpose | Key Controls |
|--------|------|---------|--------------|
| List | List.pa.yaml | Add items, see the active list, check items off to dismiss; tap a row (not the checkbox) to open detail. Header holds the title and dark-mode Toggle. | ModernTextInput, Button (add), Toggle (dark mode), Gallery, CheckBox, ModernText, GroupContainer |
| ItemDetail | ItemDetail.pa.yaml | Edit the selected item — multiline description and one or more photos. | ModernTextInput (multiline), AddMedia, Gallery (photo thumbnails), Image, Button (back/save), ModernText, GroupContainer |

## Aesthetic Direction
- Palette: clean friendly grocery feel. Light = crisp white surfaces with fresh-green primary
  actions and orange highlights. Dark = cozy dark-olive with warm-orange actions and white text.
- Card-based rows, rounded corners (Radius ~12), subtle DropShadow on cards, ≥48px touch targets.
- Layout strategy: **AutoLayout (responsive) throughout**. Tablet target. Root of each screen is
  a vertical AutoLayout `GroupContainer` filling the screen; scrollable galleries use
  `LayoutOverflowY: =LayoutOverflow.Scroll` where needed.
- Typography scale: header ~28 Bold; item names ~18 Semibold; body ~14–16 Normal.

### Theme token values (drive every color via the gblDark global)
All colors are computed with `If(gblDark, <dark>, <light>)`. **Never hardcode a single RGBA for
a color role — always branch on `gblDark`.** Use these named-formula tokens (defined in
App.pa.yaml `Formulas` is NOT used here — instead reference these helper expressions inline, or
the screen builder may copy them verbatim):

| Role | Light RGBA | Dark RGBA |
|------|-----------|-----------|
| Canvas background | RGBA(255,255,255,1) | RGBA(40,43,30,1) |
| Surface / card | RGBA(247,249,245,1) | RGBA(54,58,40,1) |
| Text primary | RGBA(28,32,28,1) | RGBA(245,245,238,1) |
| Text muted | RGBA(120,128,120,1) | RGBA(178,182,160,1) |
| Accent primary (add / check) | RGBA(56,142,60,1) | RGBA(255,150,54,1) |
| Accent secondary | RGBA(245,124,0,1) | RGBA(245,245,238,1) |
| Border subtle | RGBA(28,32,28,0.08) | RGBA(245,245,238,0.10) |

**Canonical color expressions** (use these exact formulas in YAML):
- Background: `=If(gblDark, RGBA(40,43,30,1), RGBA(255,255,255,1))`
- Surface/card: `=If(gblDark, RGBA(54,58,40,1), RGBA(247,249,245,1))`
- Text primary: `=If(gblDark, RGBA(245,245,238,1), RGBA(28,32,28,1))`
- Text muted: `=If(gblDark, RGBA(178,182,160,1), RGBA(120,128,120,1))`
- Accent primary: `=If(gblDark, RGBA(255,150,54,1), RGBA(56,142,60,1))`
- Accent secondary: `=If(gblDark, RGBA(245,245,238,1), RGBA(245,124,0,1))`
- Border subtle: `=If(gblDark, RGBA(245,245,238,0.10), RGBA(28,32,28,0.08))`

## Named Variables and Shared State
These names MUST be used consistently across both screens (the screen builders run in parallel).

| Name | Kind | Defined in | Meaning |
|------|------|-----------|---------|
| `gblDark` | Boolean global | App.OnStart (init false); flipped by header Toggle on List | Dark-mode flag. All colors branch on it. |
| `colGroceries` | Collection | App.OnStart | The grocery items (active + done). |
| `colPhotos` | Collection | App.OnStart | Photos, keyed by `ItemId` to a grocery item. |
| `gblSelectedItem` | Record global | App.OnStart (init Blank); set on List row tap | The grocery record opened on ItemDetail. |

### Key behavior formulas (use verbatim)
- **Add an item** (Add button OnSelect, List screen):
  ```
  =If(Trim(txtNewItem.Text) = "", false,
      Collect(colGroceries,
          { Id: If(IsEmpty(colGroceries), 1, Max(colGroceries, Id) + 1),
            Name: Trim(txtNewItem.Text), Done: false, Description: "" });
      Reset(txtNewItem))
  ```
  (Note: `Reset(txtNewItem)` clears the input. `txtNewItem` is the ModernTextInput's name.)
- **Active list Items** (Gallery on List): `=Filter(colGroceries, Done = false)`
- **Check off** (CheckBox OnCheck inside the gallery row): `=Patch(colGroceries, ThisItem, { Done: true })`
  - The checked item then fails the `Done = false` filter and disappears from the gallery,
    but remains in `colGroceries`.
- **Open detail** (row tap — see ItemDetail navigation note): `=Set(gblSelectedItem, ThisItem); Navigate(ItemDetail)`
- **Save description** (ItemDetail, on the description input's OnChange or a Save button):
  ```
  =Patch(colGroceries, LookUp(colGroceries, Id = gblSelectedItem.Id),
      { Description: txtDescription.Text })
  ```
- **Add a photo** (AddMedia OnChange, ItemDetail):
  ```
  =If(!IsBlank(addPhoto.Media),
      Collect(colPhotos,
          { Id: If(IsEmpty(colPhotos), 1, Max(colPhotos, Id) + 1),
            ItemId: gblSelectedItem.Id, Image: addPhoto.Media }))
  ```
  (`addPhoto` is the AddMedia control name; `.Media` is its output property holding the image.)
- **Photo thumbnails Items** (Gallery on ItemDetail): `=Filter(colPhotos, ItemId = gblSelectedItem.Id)`

## Control Definitions
Full `describe_control` output for every control type used. Only properties listed here exist —
do not invent properties.

### CheckBox
```
Control CheckBox
Family: FluentV9

Input Properties (22):
  - AccessibleLabel: Text
  - BasePaletteColor: Color
  - CheckboxSize: Number
  - Checked: Boolean
  - ContentLanguage: Text
  - DisplayMode: Enum (DisplayMode: Disabled, Edit, View)
  - Font: Enum (Font: Arial, Courier New, Dancing Script, Georgia, Great Vibes, Lato, Lato Black, Lato Hairline, Lato Light, Open Sans, Open Sans Condensed, Patrick Hand, Segoe UI, Verdana)
  - FontColor: Color
  - FontItalic: Boolean
  - FontSize: Number
  - FontStrikethrough: Boolean
  - FontUnderline: Boolean
  - FontWeight: Enum (FontWeight: Bold, Lighter, Normal, Semibold)
  - Height: Number
  - Label: Text
  - OnCheck: Boolean
  - OnSelect: Boolean
  - OnUncheck: Boolean
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional input properties if a child of a Vertical or Horizontal GroupContainer:
  - LayoutMinWidth / LayoutMaxWidth / LayoutMinHeight / LayoutMaxHeight: Number
  - FillPortions: Number
  - AlignInContainer: Enum (SetByContainer, Start, Center, End, Stretch)

Output Properties (8): Checked, ContentLanguage, DisplayMode, Height, Visible, Width, X, Y
```
**Notes:** CheckBox has **no `Fill`** property. Use `BasePaletteColor` for the check color and
`FontColor` for the label color. The state is `Checked`; the events are `OnCheck` / `OnUncheck` /
`OnSelect`. Use `OnCheck` to mark the item done.

### AddMedia
```
Control AddMedia
Family: Classic

Input Properties (41):
  - AccessibleLabel: Text
  - Align: Enum (Align: Center, Justify, Left, Right)
  - BorderColor: Color
  - BorderStyle: Enum (BorderStyle: Dashed, Dotted, None, Solid)
  - BorderThickness: Number
  - ChangePictureText: Text
  - Color: Color
  - ContentLanguage: Text
  - DisabledBorderColor / DisabledColor / DisabledFill: Color
  - DisplayMode: Enum (DisplayMode: Disabled, Edit, View)
  - Fill: Color
  - FocusedBorderColor: Color
  - FocusedBorderThickness: Number
  - Font: Enum (Font values as above)
  - FontWeight: Enum (FontWeight: Bold, Lighter, Normal, Semibold)
  - Height: Number
  - HoverBorderColor / HoverColor / HoverFill: Color
  - Italic: Boolean
  - OnChange: Boolean
  - OnSelect: Boolean
  - Padding: Number
  - PressedBorderColor / PressedColor / PressedFill: Color
  - Reset: Boolean
  - Size: Number
  - Strikethrough: Boolean
  - TabIndex: Number
  - Text: Text
  - Tooltip: Text
  - Underline: Boolean
  - UseMobileCamera: Boolean
  - VerticalAlign: Enum (VerticalAlign: Bottom, Middle, Top)
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Output Properties (40): includes Error, FileName, Media, Text, Color, Fill, ... (Media holds the captured image)
```
**Notes:** This is the photo control. Set `Text` to "Add picture". The captured image is on the
**`Media`** output property — read it as `addPhoto.Media` in the OnChange handler. `Set
UseMobileCamera: =true` to allow camera capture on tablet. AddMedia DOES have `Fill`, `Color`
(text/icon color), `Text`. Recommended control name: `addPhoto`.

### Image
```
Control Image
Family: Classic

Input Properties (40):
  - AccessibleLabel: Text
  - ApplyEXIFOrientation: Boolean
  - AutoDisableOnSelect: Boolean
  - BorderColor: Color
  - BorderStyle: Enum (BorderStyle: Dashed, Dotted, None, Solid)
  - BorderThickness: Number
  - CalculateOriginalDimensions: Boolean
  - ContentLanguage: Text
  - DisabledBorderColor / DisabledFill: Color
  - DisplayMode: Enum
  - Fill: Color
  - FlipHorizontal / FlipVertical: Boolean
  - FocusedBorderColor: Color
  - FocusedBorderThickness: Number
  - Height: Number
  - HoverBorderColor / HoverFill: Color
  - Image: Image
  - ImagePosition: Enum (ImagePosition: Center, Fill, Fit, Stretch, Tile)
  - ImageRotation: Enum (ImageRotation: None, Rotate180, Rotate270, Rotate90)
  - OnSelect: Boolean
  - PaddingBottom / PaddingLeft / PaddingRight / PaddingTop: Number
  - PressedBorderColor / PressedFill: Color
  - RadiusBottomLeft / RadiusBottomRight / RadiusTopLeft / RadiusTopRight: Number
  - TabIndex: Number
  - Tooltip: Text
  - Transparency: Number
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Output Properties (42): includes DisplayedHeight, DisplayedWidth, Image, ...
```
**Notes:** Bind the photo to the `Image` property: `Image: =ThisItem.Image` inside the photo
gallery. Use `ImagePosition: =ImagePosition.Fit` and rounded `Radius*` for thumbnails.

### ModernTextInput
```
Control ModernTextInput
Family: React

Input Properties (38):
  - AccessibleLabel: Text
  - Align: Enum (Align: Center, Justify, Left, Right)
  - Appearance: Enum (Appearance: FilledDarker, FilledLighter, Outline)
  - BasePaletteColor: Color
  - BorderColor: Color
  - BorderStyle: Enum (BorderStyle: Dashed, Dotted, None, Solid)
  - BorderThickness: Number
  - Color: Color
  - ContentLanguage: Text
  - Default: Text
  - DisplayMode: Enum
  - Fill: Color
  - Font: Enum
  - FontWeight: Enum (Bold, Lighter, Normal, Semibold)
  - Height: Number
  - Italic: Boolean
  - MaxLength: Number
  - OnChange: Boolean
  - PaddingBottom / PaddingLeft / PaddingRight / PaddingTop: Number
  - Placeholder: Text
  - RadiusBottomLeft / RadiusBottomRight / RadiusTopLeft / RadiusTopRight: Number
  - Required: Boolean
  - Size: Number
  - Strikethrough: Boolean
  - TriggerOutput: Enum (TriggerOutput: Delayed, FocusOut, Keypress)
  - Type: Enum (TextInputType: Multiline, Password, Search, SingleLine)
  - Underline: Boolean
  - ValidationState: Enum (ValidationState: Error, None)
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Output Properties (37): includes Text (the typed value), ...
```
**Notes:** Text color is the **`Color`** property (NOT FontColor). The typed value is the
**`Text`** output. Use `Placeholder` for hint text (NOT HintText). For the multiline description
on ItemDetail set `Type: =TextInputType.Multiline`. The `Type` enum name `TextInputType` has no
dot, but the new-item input uses `Type: =TextInputType.SingleLine`. Recommended names:
`txtNewItem` (List), `txtDescription` (ItemDetail). Set `Default: =gblSelectedItem.Description`
on `txtDescription` so it pre-fills the selected item's notes.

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
  - LabelPosition: Enum (Toggle.LabelPosition: Above, After, Before)
  - OnCheck: Boolean
  - OnSelect: Boolean
  - OnUncheck: Boolean
  - ToggleSize: Number
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Output Properties (8): Checked, ContentLanguage, DisplayMode, Height, Visible, Width, X, Y
```
**Notes:** Dark-mode toggle on the List header. `OnCheck: =Set(gblDark, true)` and
`OnUncheck: =Set(gblDark, false)`. Set `Checked: =gblDark` so it reflects current state.
`LabelPosition` enum name contains a dot — **must be single-quoted**:
`LabelPosition: ='Toggle.LabelPosition'.Before`. Toggle has no `Fill`; color via
`BasePaletteColor` / `FontColor`. Recommended name: `tglDark`. Use `Label: ="Dark mode"`.

### Button
```
Control Button
Family: FluentV9

Input Properties (38):
  - AcceptsFocus: Boolean
  - AccessibleLabel: Text
  - Align: Enum (Align: Center, Justify, Left, Right)
  - Appearance: Enum (ButtonCanvas.Appearance: Outline, Primary, Secondary, Subtle, Transparent)
  - BasePaletteColor: Color
  - BorderColor: Color
  - BorderRadius / BorderRadiusBottomLeft / BorderRadiusBottomRight / BorderRadiusTopLeft / BorderRadiusTopRight: Number
  - BorderStyle: Enum (BorderStyle: Dashed, Dotted, None, Solid)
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
  - Icon: Text
  - IconRotation: Number
  - IconStyle: Enum (ButtonCanvas.IconStyle: Filled, Outline)
  - Layout: Enum (ButtonCanvas.Layout: IconAfter, IconBefore, IconOnly, TextOnly)
  - OnSelect: Boolean
  - PaddingBottom / PaddingLeft / PaddingRight / PaddingTop: Number
  - Text: Text
  - VerticalAlign: Enum (VerticalAlign: Bottom, Middle, Top)
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Output Properties (10): AcceptsFocus, Appearance, ContentLanguage, DisplayMode, Height, Text, Visible, Width, X, Y
```
**Notes:** Button has **no `Fill`** property. Color it with `Appearance` +
`BasePaletteColor`. For the primary Add button use `Appearance: ='ButtonCanvas.Appearance'.Primary`
and `BasePaletteColor: =If(gblDark, RGBA(255,150,54,1), RGBA(56,142,60,1))`. The `Appearance`
enum name `ButtonCanvas.Appearance` contains a dot — **must be single-quoted**. Same for
`Layout` (`ButtonCanvas.Layout`) and `IconStyle` (`ButtonCanvas.IconStyle`). `FontColor` is
valid on Button (sets text color).

### Gallery
```
Control Gallery
Family: Classic
Variants: Vertical, Horizontal

Input Properties (27):
  - AccessibleLabel: Text
  - BorderColor: Color
  - BorderStyle: Enum (BorderStyle: Dashed, Dotted, None, Solid)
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
  - LoadingSpinner: Enum (LoadingSpinner: Controls, Data, None)
  - LoadingSpinnerColor: Color
  - NavigationStep: Number
  - Selectable: Boolean
  - ShowNavigation: Boolean
  - ShowScrollbar: Boolean
  - TabIndex: Number
  - TemplatePadding: Number
  - TemplateSize: Number
  - Transition: Enum (Transition: None, Pop, Push)
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Output Properties (23): includes AllItems, AllItemsCount, Selected, TemplateHeight, TemplateWidth, ...
```
**Notes:** Use Variant `Vertical` for the grocery list and `Horizontal` (or Vertical) for the
photo thumbnail strip. `TemplateSize` controls row size. Inside the row template, reference the
record via `ThisItem`. The gallery has no `OnSelect`; to make a row tappable to open detail,
overlay a transparent `Button` (Appearance Transparent) covering the row EXCEPT the checkbox
area, with `OnSelect: =Set(gblSelectedItem, ThisItem); Navigate(ItemDetail)`. The CheckBox sits
on top so tapping it checks off rather than navigating.

### ModernText
```
Control ModernText
Family: React

Input Properties (33):
  - AccessibleLabel: Text
  - Align: Enum (Align: Center, Justify, Left, Right)
  - AutoHeight: Boolean
  - BorderColor: Color
  - BorderStyle: Enum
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
  - PaddingBottom / PaddingLeft / PaddingRight / PaddingTop: Number
  - RadiusBottomLeft / RadiusBottomRight / RadiusTopLeft / RadiusTopRight: Number
  - Size: Number
  - Strikethrough: Boolean
  - Text: Text
  - Underline: Boolean
  - VerticalAlign: Enum (VerticalAlign: Bottom, Middle, Top)
  - Visible: Boolean
  - Width: Number
  - Wrap: Boolean
  - X: Number
  - Y: Number

Output Properties (32): includes Text, Color, ...
```
**Notes:** Text color is the **`Color`** property (NOT FontColor — ModernText has no FontColor).
Use `FontWeight`, `Size`, `Align`. Set `AutoHeight: =true` on wrapping labels. `Strikethrough`
is available if you want a done-style visual.

### GroupContainer
```
Control GroupContainer
Family: Classic
Variants: AutoLayout, GridLayout, ManualLayout

Input Properties (all variants, 20):
  - BorderColor / BorderStyle / BorderThickness
  - ContentLanguage
  - DropShadow: Enum (DropShadow: Bold, ExtraBold, Light, None, Regular, Semibold, Semilight)
  - EnableChildFocus: Boolean
  - Fill: Color
  - Height: Number
  - PaddingBottom / PaddingLeft / PaddingRight / PaddingTop: Number
  - RadiusBottomLeft / RadiusBottomRight / RadiusTopLeft / RadiusTopRight: Number
  - Visible: Boolean
  - Width / X / Y: Number

Additional for Vertical/Horizontal AutoLayout:
  - LayoutAlignItems: Enum (Center, End, Start, Stretch)
  - LayoutDirection: Enum (Horizontal, Vertical)
  - LayoutGap: Number
  - LayoutJustifyContent: Enum (Center, End, SpaceBetween, Start)
  - LayoutOverflowX / LayoutOverflowY: Enum (LayoutOverflow: Hide, Scroll)
  - LayoutWrap: Boolean

Additional for GridLayout: ChildTabPriority, LayoutGap, LayoutGridColumnMinWidth,
  LayoutGridColumns, LayoutGridRowMinHeight, LayoutGridRows, LayoutOverflowX/Y
Additional for ManualLayout: ChildTabPriority

As child of AutoLayout container: LayoutMinWidth/MaxWidth/MinHeight/MaxHeight, FillPortions,
  AlignInContainer (SetByContainer, Start, Center, End, Stretch)
```
**Notes:** `GroupContainer` has **no `OnSelect`** — it cannot be tapped. For tappable rows,
overlay a transparent `Button`. Children with fixed Width/Height inside an AutoLayout container
must set `FillPortions: =0`. Cards use `DropShadow` + `Radius*` for elevation.

## Per-Screen Specifications

### List
- **File:** List.pa.yaml
- **Archetype:** freeform
- **Purpose:** Add grocery items, view the active list, check items off to dismiss them, toggle
  dark mode, and open an item's detail by tapping its row.
- **Layout:** Root = vertical AutoLayout `GroupContainer` (`grpRoot`) filling the screen
  (`Width: =Parent.Width`, `Height: =Parent.Height`), `Fill` = background expression,
  `PaddingTop/Bottom/Left/Right: =24`, `LayoutGap: =16`,
  `LayoutDirection: =LayoutDirection.Vertical`, `LayoutAlignItems: =LayoutAlignItems.Stretch`.
  Three stacked sections:
  1. **Header** — horizontal AutoLayout `GroupContainer` (`grpHeader`),
     `LayoutJustifyContent: =LayoutJustifyContent.SpaceBetween`,
     `LayoutAlignItems: =LayoutAlignItems.Center`. Contains:
     - `lblTitle` (ModernText): `Text: ="Grocery List"`, `Size: =28`, `FontWeight: =FontWeight.Bold`,
       `Color` = text-primary expression.
     - `tglDark` (Toggle): `Checked: =gblDark`, `Label: ="Dark mode"`,
       `LabelPosition: ='Toggle.LabelPosition'.Before`, `OnCheck: =Set(gblDark, true)`,
       `OnUncheck: =Set(gblDark, false)`, `FontColor` = text-muted expression,
       `BasePaletteColor` = accent-primary expression. `FillPortions: =0`.
  2. **Add row** — horizontal AutoLayout `GroupContainer` (`grpAddRow`), `LayoutGap: =12`,
     `LayoutAlignItems: =LayoutAlignItems.Center`. Contains:
     - `txtNewItem` (ModernTextInput): `Placeholder: ="Add an item…"`,
       `Type: =TextInputType.SingleLine`, `Appearance: =Appearance.Outline`,
       `Color` = text-primary, `Fill` = surface, `FillPortions: =1`, `Height: =48`.
     - `btnAdd` (Button): `Text: ="Add"`, `Appearance: ='ButtonCanvas.Appearance'.Primary`,
       `BasePaletteColor` = accent-primary expression, `Height: =48`, `FillPortions: =0`,
       `Width: =120`. `OnSelect` = the **Add an item** formula in Named Variables section
       (references `txtNewItem` and `colGroceries`).
  3. **List** — `galItems` (Gallery, Variant Vertical): `Items: =Filter(colGroceries, Done = false)`,
     `FillPortions: =1`, `Width: =Parent.Width`, `TemplateSize: =72`, `TemplatePadding: =8`,
     `ShowScrollbar: =true`, `Fill: =RGBA(0,0,0,0)`. Row template children:
     - `grpRow` (GroupContainer, ManualLayout OR a horizontal AutoLayout sized to the template):
       card with `Fill` = surface expression, `DropShadow: =DropShadow.Light`,
       Radius* `=12`. (If using AutoLayout for the row card, it is acceptable since the gallery
       template is itself a fixed-size region — keep the row card a single horizontal AutoLayout
       container; do not nest manual inside it.)
     - `chkDone` (CheckBox): `Checked: =false` (rows start unchecked since done items are filtered
       out), `OnCheck: =Patch(colGroceries, ThisItem, { Done: true })`,
       `BasePaletteColor` = accent-primary expression, `Label: =""`. Place at the left of the row.
     - `lblItemName` (ModernText): `Text: =ThisItem.Name`, `Size: =18`,
       `FontWeight: =FontWeight.Semibold`, `Color` = text-primary, `AutoHeight: =true`.
     - `btnRowTap` (Button, transparent overlay for navigation): `Appearance:
       ='ButtonCanvas.Appearance'.Transparent`, `Text: =""`, sized to cover the row name area
       (NOT the checkbox), `OnSelect: =Set(gblSelectedItem, ThisItem); Navigate(ItemDetail)`.
       Place it BELOW/behind the checkbox in z-order so the checkbox stays tappable, or size it
       to start after the checkbox. (GroupContainer can't be clicked — this overlay is required.)
- **Data Binding:** `colGroceries` (filtered to `Done = false`); writes via `Collect` (add) and
  `Patch` (check off). Reads/writes `gblDark`. Sets `gblSelectedItem` on row tap.
- **Navigation:** Row tap → `Navigate(ItemDetail)` after `Set(gblSelectedItem, ThisItem)`.
- **State:** No screen-local OnVisible state needed (all state is global / collection-based,
  initialized in App.OnStart). Optionally re-affirm nothing; do NOT re-seed collections here.

### ItemDetail
- **File:** ItemDetail.pa.yaml
- **Archetype:** freeform
- **Purpose:** Edit the selected grocery item — multiline description and add one or more photos.
- **Layout:** Root = vertical AutoLayout `GroupContainer` (`grpRoot`) filling the screen,
  `Fill` = background expression, `PaddingTop/Bottom/Left/Right: =24`, `LayoutGap: =16`,
  `LayoutDirection: =LayoutDirection.Vertical`, `LayoutAlignItems: =LayoutAlignItems.Stretch`,
  `LayoutOverflowY: =LayoutOverflow.Scroll`. Sections:
  1. **Header** — horizontal AutoLayout `GroupContainer`, `LayoutAlignItems: =Center`,
     `LayoutGap: =12`. Contains:
     - `btnBack` (Button): `Text: ="‹ Back"`, `Appearance: ='ButtonCanvas.Appearance'.Subtle`,
       `FontColor` = accent-primary expression, `FillPortions: =0`,
       `OnSelect: =Patch(colGroceries, LookUp(colGroceries, Id = gblSelectedItem.Id),
       { Description: txtDescription.Text }); Navigate(List)` (saves description then returns).
     - `lblDetailTitle` (ModernText): `Text: =gblSelectedItem.Name`, `Size: =28`,
       `FontWeight: =FontWeight.Bold`, `Color` = text-primary, `FillPortions: =1`,
       `AutoHeight: =true`.
  2. **Description card** — `grpDescCard` (GroupContainer, vertical AutoLayout), `Fill` = surface,
     `DropShadow: =DropShadow.Light`, Radius* `=12`, padding `=16`, `LayoutGap: =8`. Contains:
     - `lblDescHeader` (ModernText): `Text: ="DESCRIPTION"`, `Size: =13`,
       `FontWeight: =FontWeight.Semibold`, `Color` = text-muted expression.
     - `txtDescription` (ModernTextInput): `Type: =TextInputType.Multiline`,
       `Default: =gblSelectedItem.Description`, `Placeholder: ="Add notes…"`,
       `Appearance: =Appearance.Outline`, `Color` = text-primary, `Fill` = background expression,
       `Height: =160`, `FillPortions: =0`, `Width: =Parent.Width - 32`.
       `OnChange: =Patch(colGroceries, LookUp(colGroceries, Id = gblSelectedItem.Id),
       { Description: Self.Text })`.
  3. **Photos card** — `grpPhotosCard` (GroupContainer, vertical AutoLayout), `Fill` = surface,
     `DropShadow: =DropShadow.Light`, Radius* `=12`, padding `=16`, `LayoutGap: =12`. Contains:
     - `lblPhotosHeader` (ModernText): `Text: ="PHOTOS"`, `Size: =13`,
       `FontWeight: =FontWeight.Semibold`, `Color` = text-muted.
     - `addPhoto` (AddMedia): `Text: ="Add picture"`, `UseMobileCamera: =true`,
       `Fill` = accent-primary expression, `Color: =RGBA(255,255,255,1)`, `Height: =48`,
       `FillPortions: =0`, `Width: =180`.
       `OnChange` = the **Add a photo** formula in Named Variables section (uses `addPhoto.Media`,
       `gblSelectedItem.Id`, `colPhotos`).
     - `galPhotos` (Gallery, Variant Vertical or Horizontal):
       `Items: =Filter(colPhotos, ItemId = gblSelectedItem.Id)`, `TemplateSize: =160`,
       `TemplatePadding: =8`, `Height: =180`, `Width: =Parent.Width - 32`, `FillPortions: =0`,
       `Fill: =RGBA(0,0,0,0)`. Row template:
       - `imgPhoto` (Image): `Image: =ThisItem.Image`, `ImagePosition: =ImagePosition.Fit`,
         Radius* `=8`, `Width: =160`, `Height: =160`.
- **Data Binding:** Reads `gblSelectedItem`; writes description to `colGroceries` via `Patch`
  (keyed by `Id`); appends photos to `colPhotos`; reads photos via
  `Filter(colPhotos, ItemId = gblSelectedItem.Id)`.
- **Navigation:** `btnBack` → `Navigate(List)` (after saving description).
- **State:** No OnVisible seeding required. `gblSelectedItem` is set by the List screen before
  navigation. `txtDescription.Default` pre-fills from `gblSelectedItem.Description`.

## TechnicalGuide Key Conventions
Screen builders MUST follow these rules (consolidated from TechnicalGuide.md):

1. **Formula prefix:** every property value that is a formula starts with `=`.
2. **Multi-line formulas:** use the `|-` block scalar; the `=` goes on the first content line:
   ```yaml
   OnSelect: |-
     =Set(gblSelectedItem, ThisItem);
     Navigate(ItemDetail)
   ```
3. **Record literals must be quoted** — `={ Done: true }` would let YAML parse `Done:` as a
   mapping key. Wrap inline record-literal formulas in single quotes, e.g.
   `OnCheck: '=Patch(colGroceries, ThisItem, { Done: true })'`. This applies to ALL the
   `Collect`/`Patch` formulas in this plan that contain `{ ... }`. Either use single-quoted
   one-liners or the `|-` block form.
4. **Strings containing `: ` must be quoted** — e.g. a placeholder like
   `Placeholder: "=Add item: name"` (none here use a colon, but keep the rule in mind).
5. **Enum escaping — names containing a dot MUST be single-quoted:**
   - `Appearance: ='ButtonCanvas.Appearance'.Primary` / `.Transparent` / `.Subtle`
   - `Layout: ='ButtonCanvas.Layout'.TextOnly`
   - `IconStyle: ='ButtonCanvas.IconStyle'.Filled`
   - `LabelPosition: ='Toggle.LabelPosition'.Before`
   Enums WITHOUT a dot are written plainly: `Type: =TextInputType.SingleLine`,
   `Type: =TextInputType.Multiline`, `Appearance: =Appearance.Outline` (the ModernTextInput
   Appearance enum is just `Appearance`, no dot), `ImagePosition: =ImagePosition.Fit`,
   `LayoutDirection: =LayoutDirection.Vertical`, `DropShadow: =DropShadow.Light`.
6. **Color property names differ by control:**
   - `ModernText` → text color is `Color` (no FontColor).
   - `ModernTextInput` → text color is `Color`; background is `Fill`.
   - `Button` → **no Fill**; use `Appearance` + `BasePaletteColor`; `FontColor` for text.
   - `CheckBox` → **no Fill**; use `BasePaletteColor` (check) + `FontColor` (label).
   - `Toggle` → **no Fill**; use `BasePaletteColor` + `FontColor`.
   - `AddMedia` → has `Fill` (button bg) and `Color` (text/icon).
   - `GroupContainer` / `Gallery` / `Image` → have `Fill`.
7. **All colors branch on `gblDark`** using the canonical expressions in the Aesthetic Direction
   section. Never hardcode a single RGBA for a themed role.
8. **GroupContainer has no OnSelect** — use a transparent `Button` overlay for clickable cards/rows.
9. **AutoLayout fixed-size children** must set `FillPortions: =0`, else the container overrides
   the fixed Width/Height.
10. **Do NOT re-seed collections** in screen OnVisible — `colGroceries`/`colPhotos`/`gblDark`/
    `gblSelectedItem` are all initialized in `App.OnStart`.
11. **Do NOT call `compile_canvas`** — the orchestrating skill handles validation.
