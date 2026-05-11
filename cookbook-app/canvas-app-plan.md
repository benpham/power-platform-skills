# Canvas App Plan — Cookbook App

## App Requirements

A cookbook app where the user can add recipe entries, including recipe name, description, ingredients with measurements, step-by-step cooking instructions, prep time, cook time, serving size, and optionally a photo. Users should be able to browse all recipes, search/filter by name or category, view full recipe details, and add/edit/delete recipes.

User preferences:
- Target users & device: Mixed / multiple devices (fully responsive AutoLayout required)
- Aesthetic direction: Soft & Approachable (rounded elements, gentle colors, friendly feel)
- Features: Browse recipes, search/filter, view recipe details, add/edit/delete recipes, ingredients with measurements, step-by-step instructions, prep/cook time, serving size, optional photo

## Working Directory

`/Users/benpham/Projects/CanvasPluginTest/power-platform-skills/cookbook-app`

## Discovery Summary

- Controls available: 121 — notable: GroupContainer, Gallery, ModernText, Button, ModernTextInput, ModernCombobox, Image, Badge, Toggle, Rectangle
- Data sources: none connected
- Connectors: none connected

Data is driven entirely by in-memory collections populated with mock data in `App.OnStart`.

## Data Source Schemas

No external data sources. All data lives in collections:

### colRecipes
Each record has these fields:
- `RecipeID` — Number (unique identifier)
- `Name` — Text (recipe name)
- `Description` — Text (short description)
- `Category` — Text (one of the category values from colCategories)
- `PrepTime` — Number (minutes)
- `CookTime` — Number (minutes)
- `Servings` — Number (serving size)
- `Ingredients` — Text (pipe-delimited list, e.g. "2 cups flour|1 tsp salt|...")
- `Instructions` — Text (pipe-delimited steps, e.g. "Mix dry ingredients.|Add wet ingredients.|...")
- `PhotoURL` — Text (optional URL string; blank for no photo)
- `DateAdded` — Date

### colCategories
Each record has:
- `Value` — Text (category name, e.g. "Breakfast", "Dinner", "Dessert")

### Key Power Fx patterns for these collections

Split ingredients into a table for gallery display:
```
ForAll(Split(varSelectedRecipe.Ingredients, "|"), {Item: ThisRecord.Value})
```

Split instructions into a table for gallery display:
```
ForAll(Split(varSelectedRecipe.Instructions, "|"), {Step: ThisRecord.Value})
```

Filter recipes by search text and category:
```
Filter(colRecipes,
  (varSearchText = "" || Search([Name, Description], varSearchText, "Name", "Description") <> Blank()) &&
  (varFilterCategory = "All" || Category = varFilterCategory)
)
```
Simplified version (works reliably in Canvas):
```
Filter(colRecipes,
  (varSearchText = "" || (Name & Description) exactin varSearchText ||
   IsBlank(varSearchText) || StartsWith(Name, varSearchText) ||
   varSearchText in Name || varSearchText in Description) &&
  (varFilterCategory = "All" || Category = varFilterCategory)
)
```
Recommended simple form:
```
Filter(colRecipes,
  (varSearchText = "" || varSearchText in Name || varSearchText in Description) &&
  (varFilterCategory = "All" || Category = varFilterCategory)
)
```

## API Details

No connectors are used.

## Screens

| Screen | File | Purpose | Key Controls |
|--------|------|---------|--------------|
| RecipeList | RecipeList.pa.yaml | Browse all recipes; search by name/text; filter by category | Gallery, ModernTextInput, ModernCombobox, Badge, Image, Button |
| RecipeDetail | RecipeDetail.pa.yaml | Full recipe view — photo, times, servings, ingredients gallery, instructions gallery | ModernText, Image, Badge, Gallery, Button |
| RecipeForm | RecipeForm.pa.yaml | Add or edit a recipe (all fields, optional photo URL) | ModernTextInput, ModernCombobox, Toggle, Button |
| Settings | Settings.pa.yaml | Dark/light mode toggle and app preferences | Toggle, ModernText, GroupContainer, Button |

Note: No separate Splash screen — `App.StartScreen` is set to `RecipeList` directly. The app opens immediately on the recipe list.

## Aesthetic Direction

- Palette: Soft & Approachable — warm culinary palette evoking natural ingredients, cream, and terracotta
- **Light palette (default):** background `RGBA(252,248,242,1)`, surface `RGBA(255,255,255,1)`, surfaceAlt `RGBA(244,238,228,1)`, textPrimary `RGBA(40,28,18,1)`, textSecondary `RGBA(130,110,90,1)`, accent `RGBA(210,120,50,1)`, onAccent `RGBA(255,255,255,1)`, border `RGBA(0,0,0,0.08)`
- **Dark palette:** background `RGBA(30,24,18,1)`, surface `RGBA(48,38,28,1)`, surfaceAlt `RGBA(62,50,38,1)`, textPrimary `RGBA(245,238,228,1)`, textSecondary `RGBA(175,160,140,1)`, accent `RGBA(210,120,50,1)`, onAccent `RGBA(255,255,255,1)`, border `RGBA(255,255,255,0.08)`
- Accent color: `RGBA(210,120,50,1)` — warm terracotta/amber (same in both palettes)
- Layout strategy: VerticalAutoLayout — fully responsive, required for mixed-device target
- Typography scale: Header 28px Bold, Section title 20px Semibold, Nav 18px Semibold, Body 15px Normal, Secondary/metadata 13px Normal, Caption/label 12px Semibold
- Border radius: 12px cards/inputs, 16px hero cards, 100px pill CTAs
- Elevation: Semilight for recipe cards; Regular for nav bars

## Named Variables and Shared State

### Theme Variables (required in every app)

All apps include a dark/light mode system. The following variables are initialised in `App.OnStart`:

```
Set(varDarkMode, false);
Set(varTheme,
  If(varDarkMode,
    {
      background:    RGBA(30, 24, 18, 1),
      surface:       RGBA(48, 38, 28, 1),
      surfaceAlt:    RGBA(62, 50, 38, 1),
      textPrimary:   RGBA(245, 238, 228, 1),
      textSecondary: RGBA(175, 160, 140, 1),
      accent:        RGBA(210, 120, 50, 1),
      onAccent:      RGBA(255, 255, 255, 1),
      border:        RGBA(255, 255, 255, 0.08),
      success:       RGBA(52, 199, 89, 1),
      error:         RGBA(255, 69, 58, 1),
      warning:       RGBA(255, 159, 10, 1)
    },
    {
      background:    RGBA(252, 248, 242, 1),
      surface:       RGBA(255, 255, 255, 1),
      surfaceAlt:    RGBA(244, 238, 228, 1),
      textPrimary:   RGBA(40, 28, 18, 1),
      textSecondary: RGBA(130, 110, 90, 1),
      accent:        RGBA(210, 120, 50, 1),
      onAccent:      RGBA(255, 255, 255, 1),
      border:        RGBA(0, 0, 0, 0.08),
      success:       RGBA(40, 167, 69, 1),
      error:         RGBA(220, 53, 69, 1),
      warning:       RGBA(255, 140, 0, 1)
    }
  )
);
```

A `ToggleTheme()` named formula is defined in `App.Formulas` — all dark-mode toggle buttons call `=ToggleTheme()`:

```
ToggleTheme() =
  Set(varDarkMode, !varDarkMode);
  Set(varTheme,
    If(varDarkMode,
      { background: RGBA(30,24,18,1), surface: RGBA(48,38,28,1), surfaceAlt: RGBA(62,50,38,1), textPrimary: RGBA(245,238,228,1), textSecondary: RGBA(175,160,140,1), accent: RGBA(210,120,50,1), onAccent: RGBA(255,255,255,1), border: RGBA(255,255,255,0.08), success: RGBA(52,199,89,1), error: RGBA(255,69,58,1), warning: RGBA(255,159,10,1) },
      { background: RGBA(252,248,242,1), surface: RGBA(255,255,255,1), surfaceAlt: RGBA(244,238,228,1), textPrimary: RGBA(40,28,18,1), textSecondary: RGBA(130,110,90,1), accent: RGBA(210,120,50,1), onAccent: RGBA(255,255,255,1), border: RGBA(0,0,0,0.08), success: RGBA(40,167,69,1), error: RGBA(220,53,69,1), warning: RGBA(255,140,0,1) }
    )
  );
```

Every screen and container references `varTheme` for all color properties:
- Screen `Fill` → `=varTheme.background`
- Card / container fill → `=varTheme.surface`
- Label `Color` (ModernText uses `Color`, not `FontColor`) → `=varTheme.textPrimary`
- Secondary label `Color` → `=varTheme.textSecondary`
- Accent elements (buttons, badges, highlights) → `=varTheme.accent`
- Text on accent backgrounds → `=varTheme.onAccent`
- Borders / separators → `=varTheme.border`

### Other Shared State

| Variable | Type | Set In | Purpose |
|----------|------|--------|---------|
| `varDarkMode` | Boolean | App.OnStart, ToggleTheme() | Tracks dark/light mode |
| `varTheme` | Record | App.OnStart, ToggleTheme() | All color tokens for current theme |
| `varSelectedRecipe` | Record | RecipeList (OnSelect) | The recipe the user tapped to view/edit |
| `varEditMode` | Boolean | RecipeForm (OnVisible) | true = editing existing, false = adding new |
| `varSearchText` | Text | RecipeList (inpSearch.OnChange) | Current search string |
| `varFilterCategory` | Text | RecipeList (cmbCategory.OnChange) | Selected category filter ("All" or a category name) |
| `varFormName` | Text | RecipeForm (OnVisible) | Bound to recipe name field while editing |
| `varFormDescription` | Text | RecipeForm (OnVisible) | Bound to description field |
| `varFormCategory` | Text | RecipeForm (OnVisible) | Bound to category combobox |
| `varFormPrepTime` | Number | RecipeForm (OnVisible) | Bound to prep time field |
| `varFormCookTime` | Number | RecipeForm (OnVisible) | Bound to cook time field |
| `varFormServings` | Number | RecipeForm (OnVisible) | Bound to servings field |
| `varFormIngredients` | Text | RecipeForm (OnVisible) | Bound to ingredients multiline field |
| `varFormInstructions` | Text | RecipeForm (OnVisible) | Bound to instructions multiline field |
| `varFormPhotoURL` | Text | RecipeForm (OnVisible) | Bound to optional photo URL field |

### Collections

| Collection | Purpose |
|------------|---------|
| `colRecipes` | All recipes — populated with mock data in App.OnStart |
| `colCategories` | Category options for the filter/form combobox |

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
  - Color: Color                          ← NOTE: ModernText uses Color, NOT FontColor
  - ContentLanguage: Text
  - DisplayMode: Enum (Disabled, Edit, View)
  - Fill: Color
  - Font: Enum (Arial, Courier New, Dancing Script, Georgia, Great Vibes, Lato, Lato Black,
               Lato Hairline, Lato Light, Open Sans, Open Sans Condensed, Patrick Hand,
               Segoe UI, Verdana)
  - FontWeight: Enum (Bold, Lighter, Normal, Semibold)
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
  - VerticalAlign: Enum (Bottom, Middle, Top)
  - Visible: Boolean
  - Width: Number
  - Wrap: Boolean
  - X: Number
  - Y: Number

Additional if child of AutoLayout GroupContainer:
  - FillPortions: Number
  - AlignInContainer: Enum (SetByContainer, Start, Center, End, Stretch)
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
  - BorderRadiusBottomLeft: Number
  - BorderRadiusBottomRight: Number
  - BorderRadiusTopLeft: Number
  - BorderRadiusTopRight: Number
  - BorderStyle: Enum (Dashed, Dotted, None, Solid)
  - BorderThickness: Number
  - ContentLanguage: Text
  - DisplayMode: Enum (Disabled, Edit, View)
  - Font: Enum
  - FontColor: Color                      ← NOTE: Button uses FontColor, NOT Color
  - FontItalic: Boolean
  - FontSize: Number
  - FontStrikethrough: Boolean
  - FontUnderline: Boolean
  - FontWeight: Enum (Bold, Lighter, Normal, Semibold)
  - Height: Number
  - Icon: Text                            ← Fluent icon name string, e.g. "Add", "ChevronLeft"
  - IconRotation: Number
  - IconStyle: Enum (ButtonCanvas.IconStyle: Filled, Outline)
  - Layout: Enum (ButtonCanvas.Layout: IconAfter, IconBefore, IconOnly, TextOnly)
  - OnSelect: Boolean
  - PaddingBottom: Number
  - PaddingLeft: Number
  - PaddingRight: Number
  - PaddingTop: Number
  - Text: Text
  - VerticalAlign: Enum (Bottom, Middle, Top)
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional if child of AutoLayout GroupContainer:
  - FillPortions: Number
  - AlignInContainer: Enum (SetByContainer, Start, Center, End, Stretch)

Enum escaping required:
  Appearance: ='ButtonCanvas.Appearance'.Primary
  Layout: ='ButtonCanvas.Layout'.IconBefore
  IconStyle: ='ButtonCanvas.IconStyle'.Filled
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
  - BorderStyle: Enum (Dashed, Dotted, None, Solid)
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
  - TriggerOutput: Enum (Delayed, FocusOut, Keypress)
  - Type: Enum (TextInputType: Multiline, Password, Search, SingleLine)
  - Underline: Boolean
  - ValidationState: Enum (Error, None)
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Output Properties (notable):
  - Text: Text                            ← read the typed value via .Text

Additional if child of AutoLayout GroupContainer:
  - FillPortions: Number

Enum escaping:
  Type: =TextInputType.Multiline
  Type: =TextInputType.Search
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
  - ShowScrollbar: Boolean               ← set to false to prevent phantom scrollbar indicators
  - TabIndex: Number
  - TemplatePadding: Number
  - TemplateSize: Number
  - Transition: Enum (None, Pop, Push)
  - Visible: Boolean
  - Width: Number                        ← MUST set Width: =Parent.Width — gallery does not auto-stretch
  - X: Number
  - Y: Number

Output Properties (notable):
  - AllItems: Table                      ← use CountRows(galXxx.AllItems) for empty state checks
  - TemplateHeight: Number
  - Selected: Record

Additional if child of AutoLayout GroupContainer:
  - FillPortions: Number                 ← set to 1 for the gallery to fill available space
```

### Image

```
Control Image
Family: Classic

Input Properties (40, notable):
  - AccessibleLabel: Text
  - BorderColor: Color
  - BorderStyle: Enum (Dashed, Dotted, None, Solid)
  - BorderThickness: Number
  - DisplayMode: Enum (Disabled, Edit, View)
  - Fill: Color
  - Height: Number
  - Image: Image                         ← accepts URL string or media reference
  - ImagePosition: Enum (Center, Fill, Fit, Stretch, Tile)
  - ImageRotation: Enum (None, Rotate180, Rotate270, Rotate90)
  - OnSelect: Boolean
  - PaddingBottom: Number
  - PaddingLeft: Number
  - PaddingRight: Number
  - PaddingTop: Number
  - RadiusBottomLeft: Number
  - RadiusBottomRight: Number
  - RadiusTopLeft: Number
  - RadiusTopRight: Number
  - Transparency: Number
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional if child of AutoLayout GroupContainer:
  - FillPortions: Number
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
  - Content: Text                        ← the badge label text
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
  - ThemeColor: Enum (BadgeCanvas.ThemeColor: Brand, Danger, Important, Informative,
                      Severe, Subtle, Success, Warning)
  - VerticalAlign: Enum (Bottom, Middle, Top)
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional if child of AutoLayout GroupContainer:
  - FillPortions: Number

Enum escaping:
  Appearance: ='BadgeCanvas.Appearance'.Tint
  Shape: ='BadgeCanvas.Shape'.Rounded
  ThemeColor: ='BadgeCanvas.ThemeColor'.Brand
```

### ModernCombobox

```
Control ModernCombobox
Family: React

IMPORTANT: ModernCombobox does not reliably respect a Height property.
Always wrap it in a GroupContainer with a fixed Height. Do NOT set Height directly on ModernCombobox.

Input Properties (41, notable):
  - AccessibleLabel: Text
  - AllowExternalSelectedItems: Boolean
  - Appearance: Enum (FilledDarker, FilledLighter, Outline)
  - BasePaletteColor: Color
  - BorderColor: Color
  - Color: Color
  - DefaultSelectedItems: Table
  - DelayOutput: Boolean
  - DisplayMode: Enum (Disabled, Edit, View)
  - Fill: Color
  - Font: Enum
  - FontWeight: Enum
  - InputTextPlaceholder: Text
  - IsSearchable: Boolean
  - ItemDisplayText: Text               ← formula like =ThisItem.Value
  - Items: Table
  - MultiValueDelimiter: Text
  - OnChange: Boolean
  - Required: Boolean
  - SelectMultiple: Boolean
  - Size: Number
  - ValidationState: Enum (Error, None)
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Output Properties (notable):
  - Selected: Record                    ← single-select; access with .Selected.Value
  - SelectedItems: Table               ← multi-select
  - SearchText: Text

Additional if child of AutoLayout GroupContainer:
  - FillPortions: Number               ← set to 1 inside the wrapper container
```

### Rectangle

```
Control Rectangle
Family: Classic

Input Properties (20, notable):
  - BorderColor: Color
  - BorderStyle: Enum (Dashed, Dotted, None, Solid)
  - BorderThickness: Number
  - DisabledFill: Color
  - DisplayMode: Enum (Disabled, Edit, View)
  - Fill: Color
  - Height: Number
  - HoverFill: Color
  - OnSelect: Boolean
  - PressedFill: Color
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional if child of AutoLayout GroupContainer:
  - FillPortions: Number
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
  - Label: Text                         ← inline label text (set to "" to hide)
  - LabelPosition: Enum (Toggle.LabelPosition: Above, After, Before)
  - OnCheck: Boolean                    ← formula when toggled ON
  - OnSelect: Boolean
  - OnUncheck: Boolean                  ← formula when toggled OFF
  - ToggleSize: Number
  - Visible: Boolean
  - Width: Number
  - X: Number
  - Y: Number

Additional if child of AutoLayout GroupContainer:
  - FillPortions: Number

Enum escaping:
  LabelPosition: ='Toggle.LabelPosition'.After
```

## Shared Component YAML

### Top Nav Bar

Used on RecipeList and Settings screens. Copy verbatim; replace only `[SCREEN_TITLE]`.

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
            BorderStyle: =BorderStyle.None
            LayoutDirection: =LayoutDirection.Horizontal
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

---

### Back Nav Bar

Used on RecipeDetail and RecipeForm screens. Copy verbatim; replace `[SCREEN_TITLE]`, `[BACK_TARGET]`, and `[BACK_TRANSITION]`.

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
            BorderStyle: =BorderStyle.None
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
            BorderStyle: =BorderStyle.None
            LayoutDirection: =LayoutDirection.Horizontal
```

---

### Root Screen Container

Every screen's outermost container. Copy verbatim — change only the `Fill` if needed (always `=varTheme.background`).

```yaml
- conRoot:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.background
      Width: =Parent.Width
      Height: =Parent.Height
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Vertical
      LayoutAlignItems: =LayoutAlignItems.Stretch
      LayoutGap: =0
```

---

### Gallery Row — Recipe Card

Used in RecipeList gallery. `TemplateSize: =100` on the parent Gallery.

```yaml
# Parent Gallery configuration (RecipeList):
# - galRecipes:
#     Control: Gallery
#     Variant: Vertical
#     Properties:
#       Items: =Filter(colRecipes, (varSearchText = "" || varSearchText in Name || varSearchText in Description) && (varFilterCategory = "All" || Category = varFilterCategory))
#       Width: =Parent.Width
#       FillPortions: =1
#       Visible: =CountRows(galRecipes.AllItems) > 0
#       TemplateSize: =100
#       TemplatePadding: =0
#       ShowScrollbar: =false
#       Fill: =RGBA(0,0,0,0)
#       OnSelect: =Set(varSelectedRecipe, ThisItem); Navigate(RecipeDetail, ScreenTransition.Cover)

# Row template children (inside the gallery):
- conRecipeRow:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.surface
      Height: =92
      LayoutDirection: =LayoutDirection.Horizontal
      LayoutAlignItems: =LayoutAlignItems.Center
      PaddingLeft: =16
      PaddingRight: =16
      LayoutGap: =12
      BorderStyle: =BorderStyle.None
    Children:
      - imgRowThumb:
          Control: Image
          Properties:
            Image: =ThisItem.PhotoURL
            Width: =64
            Height: =64
            ImagePosition: =ImagePosition.Fill
            Fill: =varTheme.surfaceAlt
            RadiusTopLeft: =12
            RadiusTopRight: =12
            RadiusBottomLeft: =12
            RadiusBottomRight: =12
            FillPortions: =0
            BorderStyle: =BorderStyle.None
      - conRowText:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =1
            LayoutDirection: =LayoutDirection.Vertical
            LayoutJustifyContent: =LayoutJustifyContent.Center
            LayoutGap: =4
            BorderStyle: =BorderStyle.None
          Children:
            - lblRowName:
                Control: ModernText
                Properties:
                  Text: =ThisItem.Name
                  Size: =15
                  FontWeight: =FontWeight.Semibold
                  Color: =varTheme.textPrimary
                  AutoHeight: =false
                  Height: =22
            - lblRowDesc:
                Control: ModernText
                Properties:
                  Text: =ThisItem.Description
                  Size: =13
                  Color: =varTheme.textSecondary
                  AutoHeight: =false
                  Height: =18
                  Wrap: =false
            - conRowMeta:
                Control: GroupContainer
                Variant: AutoLayout
                Properties:
                  Fill: =RGBA(0,0,0,0)
                  FillPortions: =0
                  LayoutDirection: =LayoutDirection.Horizontal
                  LayoutAlignItems: =LayoutAlignItems.Center
                  LayoutGap: =8
                  BorderStyle: =BorderStyle.None
                Children:
                  - bdgRowCategory:
                      Control: Badge
                      Properties:
                        Content: =ThisItem.Category
                        Appearance: ='BadgeCanvas.Appearance'.Tint
                        ThemeColor: ='BadgeCanvas.ThemeColor'.Brand
                        Shape: ='BadgeCanvas.Shape'.Rounded
                        BasePaletteColor: =varTheme.accent
                        FillPortions: =0
                  - lblRowTime:
                      Control: ModernText
                      Properties:
                        Text: =Text(ThisItem.PrepTime + ThisItem.CookTime) & " min"
                        Size: =12
                        Color: =varTheme.textSecondary
                        AutoHeight: =false
                        Height: =16
      - btnRowChevron:
          Control: Button
          Properties:
            Layout: ='ButtonCanvas.Layout'.IconOnly
            Icon: ="ChevronRight"
            IconStyle: ='ButtonCanvas.IconStyle'.Outline
            Appearance: ='ButtonCanvas.Appearance'.Transparent
            FontColor: =varTheme.textSecondary
            Height: =44
            Width: =32
            FillPortions: =0
- recRowSeparator:
    Control: Rectangle
    Properties:
      Fill: =varTheme.border
      Height: =1
      Width: =Parent.Width
      Y: =99
```

---

### Empty State

Used as a sibling of any gallery. Change `[ICON_NAME]`, `[HEADING_TEXT]`, `[SUBTEXT]`, and `[galName]`.

```yaml
- conEmptyState:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =RGBA(0,0,0,0)
      Visible: =CountRows([galName].AllItems) = 0
      FillPortions: =1
      BorderStyle: =BorderStyle.None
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

### Primary CTA Strip

Full-width action button, placed as a `FillPortions: =0` child above the bottom of the screen.

```yaml
- conCTAStrip:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =RGBA(0,0,0,0)
      FillPortions: =0
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Vertical
      LayoutAlignItems: =LayoutAlignItems.Stretch
      PaddingLeft: =16
      PaddingRight: =16
      PaddingTop: =12
      PaddingBottom: =12
    Children:
      - btnPrimaryCTA:
          Control: Button
          Properties:
            Text: ="[BUTTON_TEXT]"
            Icon: ="[ICON_NAME]"
            Layout: ='ButtonCanvas.Layout'.IconBefore
            Appearance: ='ButtonCanvas.Appearance'.Primary
            BasePaletteColor: =varTheme.accent
            FontColor: =varTheme.onAccent
            FontSize: =16
            FontWeight: =FontWeight.Semibold
            Height: =52
            OnSelect: =[ON_SELECT_FORMULA]
```

---

### Search Bar

Used at the top of RecipeList content area.

```yaml
- conSearchBar:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.surface
      FillPortions: =0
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
            Placeholder: ="Search recipes..."
            FillPortions: =1
            Height: =44
            BasePaletteColor: =varTheme.accent
            Fill: =varTheme.surfaceAlt
            Color: =varTheme.textPrimary
            OnChange: =Set(varSearchText, inpSearch.Text)
```

---

### Category Filter Row

Used below the search bar on RecipeList.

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
      - conCategoryWrapper:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =1
            Height: =44
            BorderStyle: =BorderStyle.None
            LayoutDirection: =LayoutDirection.Vertical
          Children:
            - cmbCategory:
                Control: ModernCombobox
                Properties:
                  Items: =Ungroup(Table({Value: "All"}), "Value")
                  Items: |-
                    =Sort(
                      AddColumns(
                        colCategories,
                        "SortKey", Value
                      ),
                      SortKey
                    )
                  InputTextPlaceholder: ="All categories"
                  FillPortions: =1
                  BasePaletteColor: =varTheme.accent
                  Fill: =varTheme.surface
                  Color: =varTheme.textPrimary
                  OnChange: =Set(varFilterCategory, If(IsBlank(cmbCategory.Selected), "All", cmbCategory.Selected.Value))
```

NOTE for screen builder — the Items formula for the category combobox should be written as a single valid formula. Use this simpler form:
```yaml
Items: =colCategories
OnChange: =Set(varFilterCategory, If(IsBlank(cmbCategory.Selected), "All", cmbCategory.Selected.Value))
```

---

### Form Field — Text Input

Used in RecipeForm. Copy and substitute `[LABEL_TEXT]`, `[PLACEHOLDER_TEXT]`, `[VAR_VALUE]`, and the control name suffix.

```yaml
- conField:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =RGBA(0,0,0,0)
      FillPortions: =0
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Vertical
      LayoutGap: =6
    Children:
      - lblFieldLabel:
          Control: ModernText
          Properties:
            Text: ="[LABEL_TEXT]"
            Size: =13
            FontWeight: =FontWeight.Semibold
            Color: =varTheme.textSecondary
            AutoHeight: =true
      - inpField:
          Control: ModernTextInput
          Properties:
            Placeholder: ="[PLACEHOLDER_TEXT]"
            Default: =[VAR_VALUE]
            Height: =44
            BasePaletteColor: =varTheme.accent
            Fill: =varTheme.surfaceAlt
            Color: =varTheme.textPrimary
            OnChange: =Set([VAR_VALUE], inpField.Text)
```

---

### Form Field — Multiline Text

Used for Ingredients and Instructions in RecipeForm.

```yaml
- conMultilineField:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =RGBA(0,0,0,0)
      FillPortions: =0
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Vertical
      LayoutGap: =6
    Children:
      - lblMultilineLabel:
          Control: ModernText
          Properties:
            Text: ="[LABEL_TEXT]"
            Size: =13
            FontWeight: =FontWeight.Semibold
            Color: =varTheme.textSecondary
            AutoHeight: =true
      - lblMultilineHint:
          Control: ModernText
          Properties:
            Text: ="[HINT_TEXT]"
            Size: =12
            Color: =varTheme.textSecondary
            AutoHeight: =true
      - inpMultiline:
          Control: ModernTextInput
          Properties:
            Type: =TextInputType.Multiline
            Placeholder: ="[PLACEHOLDER_TEXT]"
            Default: =[VAR_VALUE]
            Height: =120
            BasePaletteColor: =varTheme.accent
            Fill: =varTheme.surfaceAlt
            Color: =varTheme.textPrimary
            OnChange: =Set([VAR_VALUE], inpMultiline.Text)
```

---

### Form Field — Category Combobox

Used in RecipeForm.

```yaml
- conCategoryField:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =RGBA(0,0,0,0)
      FillPortions: =0
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Vertical
      LayoutGap: =6
    Children:
      - lblCategoryLabel:
          Control: ModernText
          Properties:
            Text: ="Category"
            Size: =13
            FontWeight: =FontWeight.Semibold
            Color: =varTheme.textSecondary
            AutoHeight: =true
      - conCategoryComboWrapper:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =0
            Height: =44
            BorderStyle: =BorderStyle.None
            LayoutDirection: =LayoutDirection.Vertical
          Children:
            - cmbFormCategory:
                Control: ModernCombobox
                Properties:
                  Items: =colCategories
                  ItemDisplayText: =ThisItem.Value
                  InputTextPlaceholder: ="Select a category"
                  FillPortions: =1
                  BasePaletteColor: =varTheme.accent
                  Fill: =varTheme.surfaceAlt
                  Color: =varTheme.textPrimary
                  OnChange: =Set(varFormCategory, If(IsBlank(cmbFormCategory.Selected), "", cmbFormCategory.Selected.Value))
```

---

### Dark Mode Toggle Row

Used in Settings screen.

```yaml
- conToggleRow:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.surface
      FillPortions: =0
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Horizontal
      LayoutAlignItems: =LayoutAlignItems.Center
      LayoutJustifyContent: =LayoutJustifyContent.SpaceBetween
      PaddingLeft: =16
      PaddingRight: =16
      PaddingTop: =16
      PaddingBottom: =16
      RadiusTopLeft: =12
      RadiusTopRight: =12
      RadiusBottomLeft: =12
      RadiusBottomRight: =12
    Children:
      - conToggleLabel:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =1
            BorderStyle: =BorderStyle.None
            LayoutDirection: =LayoutDirection.Vertical
            LayoutGap: =4
          Children:
            - txtToggleLabel:
                Control: ModernText
                Properties:
                  Text: ="Dark Mode"
                  Size: =16
                  FontWeight: =FontWeight.Semibold
                  Color: =varTheme.textPrimary
                  AutoHeight: =true
            - txtToggleDesc:
                Control: ModernText
                Properties:
                  Text: ="Switch between light and dark theme"
                  Size: =12
                  Color: =varTheme.textSecondary
                  AutoHeight: =true
      - togDarkMode:
          Control: Toggle
          Properties:
            Checked: =varDarkMode
            BasePaletteColor: =varTheme.accent
            Label: =""
            FillPortions: =0
            OnCheck: =ToggleTheme()
            OnUncheck: =ToggleTheme()
```

## Per-Screen Specifications

---

### RecipeList

- **File:** RecipeList.pa.yaml
- **Purpose:** The main browse screen. Users see all recipes in a scrollable gallery with a thumbnail image, name, description snippet, category badge, and total time. They can search by text and filter by category. A FAB-style Add button navigates to the form.
- **Layout:** VerticalAutoLayout root container. Structure: `conRoot` (Vertical, Stretch) → `conNavBar` (fixed 64px) → `conContent` (FillPortions=1, Vertical, Scroll) → [`conSearchBar`, `conFilterRow`, `galRecipes` + `conEmptyState`] → `conCTAStrip` (fixed, outside conContent, FillPortions=0)
- **Key Controls:**
  - `conNavBar` — top nav bar with title "My Recipes", dark mode toggle, settings button
  - `inpSearch` — search bar (ModernTextInput, Search type), sets `varSearchText`
  - `cmbCategory` — category filter combobox (ModernCombobox), sets `varFilterCategory`
  - `galRecipes` — vertical gallery, Items filtered by `varSearchText` and `varFilterCategory`; OnSelect sets `varSelectedRecipe` and navigates to RecipeDetail
  - `conEmptyState` — shown when gallery has 0 items
  - `conCTAStrip` — "Add Recipe" button navigates to RecipeForm (varEditMode = false)
- **Shared Components:**
  - Top Nav Bar: title = "My Recipes"; Settings button navigates to Settings; dark mode toggle calls ToggleTheme()
  - Root Screen Container
  - Search Bar (varSearchText)
  - Category Filter Row (varFilterCategory)
  - Gallery Row — Recipe Card (TemplateSize=100)
  - Empty State: icon="InboxEmpty", heading="No recipes yet", subtext="Tap Add Recipe to get started"
  - Primary CTA Strip: text="Add Recipe", icon="Add", OnSelect = `Set(varEditMode, false); Set(varSelectedRecipe, Blank()); Navigate(RecipeForm, ScreenTransition.Cover)`
- **Data Binding:**
  - Gallery Items: `=Filter(colRecipes, (varSearchText = "" || varSearchText in Name || varSearchText in Description) && (varFilterCategory = "All" || Category = varFilterCategory))`
  - Gallery OnSelect: `=Set(varSelectedRecipe, ThisItem); Navigate(RecipeDetail, ScreenTransition.Cover)`
- **Navigation:** → RecipeDetail (Cover, on recipe tap), → RecipeForm (Cover, Add button), → Settings (Cover, settings icon)
- **State (OnVisible):**
  ```
  =Set(varSearchText, "");
  Set(varFilterCategory, "All")
  ```
- **Theme usage:** Screen Fill = `=varTheme.background`. All colors via varTheme. Nav bar includes dark mode toggle.

---

### RecipeDetail

- **File:** RecipeDetail.pa.yaml
- **Purpose:** Full recipe view. Displays the recipe photo (or a placeholder), name, category badge, prep/cook/serving stats, a gallery of ingredients, and a numbered gallery of instructions. Edit and Delete action buttons at the bottom.
- **Layout:** VerticalAutoLayout root container. Structure: `conRoot` → `conBackNavBar` (fixed 64px) → `conScrollContent` (FillPortions=1, Vertical, LayoutOverflowY=Scroll) → [photo, name/badge, stat row, ingredients section, instructions section] → `conActionStrip` (fixed FillPortions=0, two buttons side by side)
- **Key Controls:**
  - `conBackNavBar` — back nav bar, title = recipe name from `varSelectedRecipe.Name`, back navigates to RecipeList (UnCover)
  - `imgRecipePhoto` — full-width recipe photo (Image control, 220px height, ImagePosition=Fill, radius 16px); visible only when `varSelectedRecipe.PhotoURL <> ""`; a placeholder container with the same dimensions shown when no photo
  - `txtRecipeName` — ModernText, Size=28, Bold, `varSelectedRecipe.Name`
  - `bdgRecipeCategory` — Badge, `varSelectedRecipe.Category`, Tint appearance, Brand theme color
  - `conStatRow` — horizontal row of 3 stat cards: Prep Time, Cook Time, Servings (use Stat Card pattern from ComponentLibrary, Height=96)
  - `txtIngredientsHeader` — section header "Ingredients"
  - `galIngredients` — vertical gallery, Items = `ForAll(Split(varSelectedRecipe.Ingredients, "|"), {Item: ThisRecord.Value})`, TemplateSize=40, simple rows with bullet icon
  - `txtInstructionsHeader` — section header "Instructions"
  - `galInstructions` — vertical gallery, Items = `ForAll(Split(varSelectedRecipe.Instructions, "|"), {Step: ThisRecord.Value})`, TemplateSize=64 (multi-line), numbered rows
  - `conActionStrip` — two equal buttons: Edit (navigates to RecipeForm with varEditMode=true) and Delete (removes record from colRecipes and navigates back)
- **Shared Components:**
  - Back Nav Bar: title from `varSelectedRecipe.Name`, back target = RecipeList, transition = ScreenTransition.UnCover
  - Root Screen Container
  - Stat Card Row (3 cards: PrepTime, CookTime, Servings)
- **Data Binding:**
  - All display fields read from `varSelectedRecipe`
  - Ingredients gallery: `=ForAll(Split(varSelectedRecipe.Ingredients, "|"), {Item: ThisRecord.Value})`
  - Instructions gallery: `=ForAll(Split(varSelectedRecipe.Instructions, "|"), {Step: ThisRecord.Value})`
- **Navigation:** → RecipeList (UnCover, back button), → RecipeForm (Cover, Edit button)
- **State (OnVisible):** No OnVisible needed — `varSelectedRecipe` is already set before navigating here.
- **Action Strip detail:**
  ```yaml
  - conActionStrip:
      Control: GroupContainer
      Variant: AutoLayout
      Properties:
        Fill: =RGBA(0,0,0,0)
        FillPortions: =0
        BorderStyle: =BorderStyle.None
        LayoutDirection: =LayoutDirection.Horizontal
        LayoutAlignItems: =LayoutAlignItems.Stretch
        LayoutGap: =12
        PaddingLeft: =16
        PaddingRight: =16
        PaddingTop: =12
        PaddingBottom: =12
      Children:
        - btnEditRecipe:
            Control: Button
            Properties:
              Text: ="Edit Recipe"
              Icon: ="Edit"
              Layout: ='ButtonCanvas.Layout'.IconBefore
              Appearance: ='ButtonCanvas.Appearance'.Outline
              BasePaletteColor: =varTheme.accent
              FontColor: =varTheme.accent
              FontSize: =15
              FontWeight: =FontWeight.Semibold
              Height: =52
              FillPortions: =1
              OnSelect: |-
                =Set(varEditMode, true);
                Navigate(RecipeForm, ScreenTransition.Cover)
        - btnDeleteRecipe:
            Control: Button
            Properties:
              Text: ="Delete"
              Icon: ="Delete"
              Layout: ='ButtonCanvas.Layout'.IconBefore
              Appearance: ='ButtonCanvas.Appearance'.Outline
              BasePaletteColor: =varTheme.error
              FontColor: =varTheme.error
              FontSize: =15
              FontWeight: =FontWeight.Semibold
              Height: =52
              FillPortions: =0
              Width: =120
              OnSelect: |-
                =Remove(colRecipes, varSelectedRecipe);
                Navigate(RecipeList, ScreenTransition.UnCover)
  ```
- **Stat cards detail** — use the ComponentLibrary Stat Card pattern with these substitutions:
  - Card 1: value = `=Text(varSelectedRecipe.PrepTime) & " min"`, label = "Prep Time"
  - Card 2: value = `=Text(varSelectedRecipe.CookTime) & " min"`, label = "Cook Time"
  - Card 3: value = `=Text(varSelectedRecipe.Servings)`, label = "Servings"
- **Ingredients gallery row detail:**
  ```yaml
  - conIngredientRow:
      Control: GroupContainer
      Variant: AutoLayout
      Properties:
        Fill: =RGBA(0,0,0,0)
        Height: =36
        BorderStyle: =BorderStyle.None
        LayoutDirection: =LayoutDirection.Horizontal
        LayoutAlignItems: =LayoutAlignItems.Center
        LayoutGap: =8
        PaddingLeft: =16
        PaddingRight: =16
      Children:
        - rectBullet:
            Control: Rectangle
            Properties:
              Fill: =varTheme.accent
              Width: =6
              Height: =6
              RadiusTopLeft: =3
              RadiusTopRight: =3
              RadiusBottomLeft: =3
              RadiusBottomRight: =3
              FillPortions: =0
        - lblIngredient:
            Control: ModernText
            Properties:
              Text: =ThisItem.Item
              Size: =14
              Color: =varTheme.textPrimary
              AutoHeight: =false
              Height: =20
              FillPortions: =1
  ```
- **Instructions gallery row detail** (TemplateSize=72, multi-line):
  ```yaml
  - conInstructionRow:
      Control: GroupContainer
      Variant: AutoLayout
      Properties:
        Fill: =RGBA(0,0,0,0)
        Height: =64
        BorderStyle: =BorderStyle.None
        LayoutDirection: =LayoutDirection.Horizontal
        LayoutAlignItems: =LayoutAlignItems.Start
        LayoutGap: =12
        PaddingLeft: =16
        PaddingRight: =16
        PaddingTop: =8
      Children:
        - conStepNum:
            Control: GroupContainer
            Variant: AutoLayout
            Properties:
              Fill: =varTheme.accent
              Width: =28
              Height: =28
              FillPortions: =0
              BorderStyle: =BorderStyle.None
              RadiusTopLeft: =14
              RadiusTopRight: =14
              RadiusBottomLeft: =14
              RadiusBottomRight: =14
              LayoutDirection: =LayoutDirection.Vertical
              LayoutAlignItems: =LayoutAlignItems.Center
              LayoutJustifyContent: =LayoutJustifyContent.Center
            Children:
              - txtStepNum:
                  Control: ModernText
                  Properties:
                    Text: =Text(CountRows(Filter(galInstructions.AllItems, Step <= ThisItem.Step)) )
                    Size: =13
                    FontWeight: =FontWeight.Bold
                    Color: =varTheme.onAccent
                    AutoHeight: =false
                    Height: =18
        - lblInstruction:
            Control: ModernText
            Properties:
              Text: =ThisItem.Step
              Size: =14
              Color: =varTheme.textPrimary
              AutoHeight: =true
              FillPortions: =1
              Wrap: =true
  ```
  NOTE: For step numbering, use `=Text(ThisItem.ItemIndex)` if gallery exposes ItemIndex, otherwise use a simpler approach: since instructions are ordered, just show the index using the gallery's built-in row number. A reliable simple approach is:
  ```yaml
  Text: =Text(CountRows(Filter(galInstructions.AllItems, Step <= ThisItem.Step)))
  ```
  Or even simpler — use the template index directly. Screen builder should use `Text(CountRows(FirstN(galInstructions.AllItems, galInstructions.VisibleIndex + 1)))` — but the most reliable approach for sequential numbering in a Canvas gallery is to add an index column:
  ```
  Items: =ForAll(Sequence(CountRows(Split(varSelectedRecipe.Instructions, "|"))), {StepNum: Value, Step: Index(Split(varSelectedRecipe.Instructions, "|"), Value).Value})
  ```
  Then reference `ThisItem.StepNum` for the number and `ThisItem.Step` for the text.
- **Theme usage:** Screen Fill = `=varTheme.background`. All colors via varTheme.

---

### RecipeForm

- **File:** RecipeForm.pa.yaml
- **Purpose:** Add a new recipe or edit an existing one. A scrollable form with fields for all recipe attributes. Save button writes to the collection; Cancel navigates back without changes. Title dynamically shows "Add Recipe" or "Edit Recipe" based on `varEditMode`.
- **Layout:** VerticalAutoLayout root container. Structure: `conRoot` → `conBackNavBar` (fixed 64px) → `conFormScroll` (FillPortions=1, Vertical, LayoutOverflowY=Scroll, PaddingBottom=16) → [all form fields in a vertical stack with PaddingLeft/Right=16 and LayoutGap=16] → `conFormActions` (fixed FillPortions=0, two buttons)
- **Key Controls:**
  - `conBackNavBar` — back nav bar with dynamic title `=If(varEditMode, "Edit Recipe", "Add Recipe")`, Cancel button navigates back
  - `inpName` — recipe name (ModernTextInput, SingleLine)
  - `inpDescription` — description (ModernTextInput, Multiline, Height=80)
  - `cmbFormCategory` — category combobox (ModernCombobox wrapped in container)
  - `inpPrepTime` — prep time in minutes (ModernTextInput, SingleLine, numeric)
  - `inpCookTime` — cook time in minutes (ModernTextInput, SingleLine, numeric)
  - `inpServings` — serving size (ModernTextInput, SingleLine, numeric)
  - `inpIngredients` — ingredients pipe-delimited (ModernTextInput, Multiline, Height=120, hint text explains format)
  - `inpInstructions` — instructions pipe-delimited (ModernTextInput, Multiline, Height=180, hint text explains format)
  - `inpPhotoURL` — optional photo URL (ModernTextInput, SingleLine)
  - `conFormActions` — Save and Cancel buttons
- **Shared Components:**
  - Back Nav Bar: title = `=If(varEditMode, "Edit Recipe", "Add Recipe")`, back navigates to RecipeDetail if editing (UnCover) or RecipeList if adding (UnCover). Use: `=If(varEditMode, Navigate(RecipeDetail, ScreenTransition.UnCover), Navigate(RecipeList, ScreenTransition.UnCover))`
  - Root Screen Container
  - Form Field — Text Input (used for Name, PrepTime, CookTime, Servings, PhotoURL)
  - Form Field — Multiline Text (used for Description, Ingredients, Instructions)
  - Form Field — Category Combobox
- **Data Binding:**
  - OnVisible initialises all varForm* variables:
    ```
    =Set(varFormName, If(varEditMode, varSelectedRecipe.Name, ""));
    Set(varFormDescription, If(varEditMode, varSelectedRecipe.Description, ""));
    Set(varFormCategory, If(varEditMode, varSelectedRecipe.Category, ""));
    Set(varFormPrepTime, If(varEditMode, varSelectedRecipe.PrepTime, 0));
    Set(varFormCookTime, If(varEditMode, varSelectedRecipe.CookTime, 0));
    Set(varFormServings, If(varEditMode, varSelectedRecipe.Servings, 1));
    Set(varFormIngredients, If(varEditMode, varSelectedRecipe.Ingredients, ""));
    Set(varFormInstructions, If(varEditMode, varSelectedRecipe.Instructions, ""));
    Set(varFormPhotoURL, If(varEditMode, varSelectedRecipe.PhotoURL, ""))
    ```
  - Each `inpXxx.OnChange` calls `Set(varFormXxx, inpXxx.Text)` or `Set(varFormXxx, Value(inpXxx.Text))` for numeric fields
- **Navigation:** → RecipeList (UnCover, cancel when adding), → RecipeDetail (UnCover, cancel when editing), → RecipeDetail (Cover after save when editing), → RecipeList (Cover after save when adding)
- **Save logic:**
  ```
  =If(varEditMode,
    Patch(colRecipes, varSelectedRecipe,
      {Name: varFormName, Description: varFormDescription, Category: varFormCategory,
       PrepTime: Value(inpPrepTime.Text), CookTime: Value(inpCookTime.Text),
       Servings: Value(inpServings.Text), Ingredients: varFormIngredients,
       Instructions: varFormInstructions, PhotoURL: varFormPhotoURL});
    Set(varSelectedRecipe, LookUp(colRecipes, RecipeID = varSelectedRecipe.RecipeID));
    Navigate(RecipeDetail, ScreenTransition.UnCover),
    Collect(colRecipes,
      {RecipeID: CountRows(colRecipes) + 1, Name: varFormName,
       Description: varFormDescription, Category: varFormCategory,
       PrepTime: Value(inpPrepTime.Text), CookTime: Value(inpCookTime.Text),
       Servings: Value(inpServings.Text), Ingredients: varFormIngredients,
       Instructions: varFormInstructions, PhotoURL: varFormPhotoURL,
       DateAdded: Today()});
    Navigate(RecipeList, ScreenTransition.UnCover)
  )
  ```
- **Form Actions Strip:**
  ```yaml
  - conFormActions:
      Control: GroupContainer
      Variant: AutoLayout
      Properties:
        Fill: =varTheme.surface
        FillPortions: =0
        BorderStyle: =BorderStyle.None
        LayoutDirection: =LayoutDirection.Horizontal
        LayoutAlignItems: =LayoutAlignItems.Stretch
        LayoutGap: =12
        PaddingLeft: =16
        PaddingRight: =16
        PaddingTop: =12
        PaddingBottom: =12
        DropShadow: =DropShadow.Regular
      Children:
        - btnCancelForm:
            Control: Button
            Properties:
              Text: ="Cancel"
              Layout: ='ButtonCanvas.Layout'.TextOnly
              Appearance: ='ButtonCanvas.Appearance'.Outline
              BasePaletteColor: =varTheme.accent
              FontColor: =varTheme.textSecondary
              FontSize: =15
              FontWeight: =FontWeight.Semibold
              Height: =52
              FillPortions: =1
              OnSelect: =If(varEditMode, Navigate(RecipeDetail, ScreenTransition.UnCover), Navigate(RecipeList, ScreenTransition.UnCover))
        - btnSaveForm:
            Control: Button
            Properties:
              Text: ="Save Recipe"
              Icon: ="CheckmarkCircle"
              Layout: ='ButtonCanvas.Layout'.IconBefore
              Appearance: ='ButtonCanvas.Appearance'.Primary
              BasePaletteColor: =varTheme.accent
              FontColor: =varTheme.onAccent
              FontSize: =15
              FontWeight: =FontWeight.Semibold
              Height: =52
              FillPortions: =1
              OnSelect: |-
                =If(varEditMode,
                  Patch(colRecipes, varSelectedRecipe,
                    {Name: varFormName, Description: varFormDescription,
                     Category: varFormCategory,
                     PrepTime: Value(inpPrepTime.Text),
                     CookTime: Value(inpCookTime.Text),
                     Servings: Value(inpServings.Text),
                     Ingredients: varFormIngredients,
                     Instructions: varFormInstructions,
                     PhotoURL: varFormPhotoURL});
                  Set(varSelectedRecipe, LookUp(colRecipes, RecipeID = varSelectedRecipe.RecipeID));
                  Navigate(RecipeDetail, ScreenTransition.UnCover),
                  Collect(colRecipes,
                    {RecipeID: CountRows(colRecipes) + 1,
                     Name: varFormName,
                     Description: varFormDescription,
                     Category: varFormCategory,
                     PrepTime: Value(inpPrepTime.Text),
                     CookTime: Value(inpCookTime.Text),
                     Servings: Value(inpServings.Text),
                     Ingredients: varFormIngredients,
                     Instructions: varFormInstructions,
                     PhotoURL: varFormPhotoURL,
                     DateAdded: Today()});
                  Navigate(RecipeList, ScreenTransition.UnCover)
                )
  ```
- **Theme usage:** Screen Fill = `=varTheme.background`. All colors via varTheme.

---

### Settings

- **File:** Settings.pa.yaml
- **Purpose:** User preference panel. Exposes the dark/light mode toggle in a dedicated full-screen view.
- **Layout:** VerticalAutoLayout root container. Structure: `conRoot` → `conBackNavBar` (fixed 64px, back to RecipeList) → `conSettingsScroll` (FillPortions=1, Vertical, LayoutOverflowY=Scroll, PaddingLeft=16, PaddingRight=16, PaddingTop=16, LayoutGap=16) → [section header "Appearance", dark mode toggle row, section header "About", info card with app info]
- **Key Controls:**
  - `conBackNavBar` — back nav with title "Settings", back navigates to RecipeList (UnCover)
  - Section header "Appearance" (ModernText, 12px Semibold, textSecondary)
  - Dark mode toggle row (Toggle pattern from Shared Components) — `Checked: =varDarkMode`, OnCheck/OnUncheck both call `ToggleTheme()`
  - Section header "About" (ModernText)
  - Info card — app name "My Cookbook", version "1.0", description text (use Info Card pattern)
- **Shared Components:**
  - Back Nav Bar: title = "Settings", back target = RecipeList, transition = ScreenTransition.UnCover
  - Root Screen Container
  - Dark Mode Toggle Row
  - Info Card (for about section)
- **Data Binding:** `varDarkMode` (Boolean), `varTheme` (Record)
- **Navigation:** Back button → RecipeList (UnCover)
- **State:** No OnVisible state; `varDarkMode` and `varTheme` are already set at App level.
- **Theme usage:** Screen Fill = `=varTheme.background`. All colors via varTheme.

## TechnicalGuide Key Conventions

Screen builders must follow these rules exactly when writing YAML:

### Formula prefix
Every property value that is a formula must start with `=`:
```yaml
Text: =varSelectedRecipe.Name
Fill: =varTheme.surface
Height: =64
```

### Multi-line formulas
Use `|-` block scalar. The `=` goes on the first content line, NOT on the `|-` line:
```yaml
OnSelect: |-
  =Set(varA, 1);
  Set(varB, 2)
```

### String quoting
Strings containing `: ` must be quoted:
```yaml
HintText: ="Enter ingredients: one per line"
```

### Record literals must be quoted
Power Fx record literals inside YAML scalars must be wrapped in quotes to prevent YAML parsing `Key:` as a mapping:
```yaml
# WRONG
Default: ={Value: "Tab1"}
# RIGHT
Default: '={Value: "Tab1"}'
```

### Enum escaping
Enum names containing `.` must be escaped with single quotes:
```yaml
Appearance: ='ButtonCanvas.Appearance'.Primary
Layout: ='ButtonCanvas.Layout'.IconBefore
IconStyle: ='ButtonCanvas.IconStyle'.Filled
Appearance: ='BadgeCanvas.Appearance'.Tint
Shape: ='BadgeCanvas.Shape'.Rounded
ThemeColor: ='BadgeCanvas.ThemeColor'.Brand
LabelPosition: ='Toggle.LabelPosition'.After
```

### Colors — NO hardcoding
Never use `Color.White`, `RGBA(255,255,255,1)`, or any hardcoded color except `RGBA(0,0,0,0)` (transparent). All colors must reference `varTheme` tokens:
```yaml
Fill: =varTheme.surface          # card backgrounds
Fill: =varTheme.background       # screen fills
Fill: =varTheme.surfaceAlt       # nested/alternate surfaces
Color: =varTheme.textPrimary     # ModernText, ModernTextInput
Color: =varTheme.textSecondary   # secondary text
FontColor: =varTheme.accent      # Button, Badge active/accent
FontColor: =varTheme.onAccent    # text ON accent-colored backgrounds
Fill: =varTheme.border           # separator rectangles (Height=1)
BasePaletteColor: =varTheme.accent  # tints inputs and buttons
```

### ModernText uses Color, not FontColor
```yaml
# ModernText:
Color: =varTheme.textPrimary    ← CORRECT
FontColor: =varTheme.textPrimary  ← WRONG (Button property, not ModernText)
```

### AutoLayout children rules
- Root container: `Width: =Parent.Width`, `Height: =Parent.Height`, `LayoutAlignItems: =LayoutAlignItems.Stretch`
- Fixed-height children (nav bars, CTAs): `FillPortions: =0` with explicit `Height`
- Scrollable content section: `FillPortions: =1`
- Gallery controls: always set `Width: =Parent.Width` explicitly — they do not auto-stretch
- Every gallery: set `ShowScrollbar: =false`

### BorderStyle on containers
Always set `BorderStyle: =BorderStyle.None` on GroupContainers that should be borderless (GroupContainer has a visible border by default).

### Minimum touch target
Every interactive Button must have `Height: =44` at minimum (44–52px for primary actions).

### Screen transitions
- List → Detail (deeper): `ScreenTransition.Cover`
- Detail → List (back): `ScreenTransition.UnCover`
- Tab switches (same level): `ScreenTransition.Fade`
- Settings (overlay feel): `ScreenTransition.Cover` to open, `ScreenTransition.UnCover` to close

### GroupContainer cannot be clicked
`GroupContainer` has no `OnSelect`. For clickable cards/rows, use a transparent overlay `Button` or `Rectangle`, or use `ModernCard`. In this app, gallery rows are made clickable via the gallery's own `OnSelect` property.
