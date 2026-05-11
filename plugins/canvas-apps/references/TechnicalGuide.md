# Canvas App YAML Generation Guide

This guide captures best practices and learnings for generating Canvas App YAML screens.

## Quick Start Checklist

When generating a new Canvas App screen:

Always review this technical guide AND the design guide prior to designing a screen.

1. ⚠️ **Run `list_controls` FIRST — this is non-optional** - Controls you don't know exist can't influence your design. Skipping this step leads to rebuilding things like `Avatar`, `Badge`, `Progress`, `ModernTabList`, and `ModernCard` from scratch using primitive controls. Run `list_controls` before planning layout or choosing any control type.
2. ✅ **Explore examples** - Review existing `.pa.yaml` files for patterns if available
3. ✅ **Plan state management** - Identify what variables you need (Set() calls)
4. ✅ **Choose layout strategy** - ManualLayout for precise control, AutoLayout for responsive design
5. ✅ **Select control types** - Match controls to use case
6. ✅ **Write formulas carefully** - Use Power Fx syntax with `=` prefix
7. ✅ **Validate early and often** - Use `compile_canvas` tool to catch errors

## File Structure

Have one .pa.yaml file for the App object, and a separate file for each screen.

```yaml
Screens:
  ScreenName:
    Properties:          # Optional screen-level properties
      Fill: =RGBA(...)
      OnVisible: |-      # Initialize variables on screen load
        =Set(var1, value);
        Set(var2, value)
    Children:
      - ControlName:
          Control: ControlType
          Variant: VariantName    # Optional
          Properties:
            PropertyName: =formula
          Children:      # Only for controls with children
            - NestedControl:
                ...
```

## YAML Syntax Rules

### Multi-line formulas — use `|-`

Any formula that spans multiple lines must use the `|-` block scalar. The `=` prefix goes on the first content line, not on the `|-` line:

```yaml
OnSelect: |-
  =Set(x, 1);
  Set(y, 2)
```

Single-line formulas can be written inline:

```yaml
Text: =firstName & " " & lastName
```

### Strings that contain `: ` must be quoted

YAML treats `key: value` as a mapping. If a plain string value contains a colon followed by a space, wrap the whole value in quotes:

```yaml
# WRONG — YAML parses "Label: something" as a nested mapping key
HintText: =Label: enter a value

# RIGHT
HintText: ="Label: enter a value"
```

### Power Fx record literals must be quoted — `={Value: "..."}` will fail

⚠️ This is a common source of hard-to-diagnose errors. A Power Fx record literal looks like `{Value: "x"}`, but in a YAML plain scalar that `Value:` is parsed as a YAML mapping key before Power Fx ever sees it. Always wrap record literals in a quoted YAML string:

```yaml
# WRONG — YAML parses `Value:` as a mapping key, formula never runs
Default: ={Value: "Tab1"}

# RIGHT — outer quotes make the whole thing a YAML string first
Default: "={Value: ""Tab1""}"

# Also valid — single quotes (no escaping needed for inner double quotes)
Default: '={Value: "Tab1"}'
```

This applies anywhere a record literal appears inline: `Default`, `Selected`, `Items` (when hardcoded), and similar properties. `ModernTabList.Default` is the most common place this bites.

## Control Type Selection

**⚠️ Required — not optional:** Run list_controls before planning your layout. Controls you don't know exist can't influence your design, and the catalog includes high-level controls (`Avatar`, `Badge`, `Progress`, `ModernTabList`, `ModernCard`, and others) that are easy to miss and expensive to reinvent with primitives.

### Layout Containers

| Use Case | Control Type | Variant |
|----------|--------------|---------|
| Precise positioning | `GroupContainer` | `ManualLayout` |
| Horizontal Responsive layout | `GroupContainer` | `Horizontal` with `LayoutDirection: =LayoutDirection.Horizontal` |
| Vertical Responsive layout | `GroupContainer` | `Vertical` with `LayoutDirection: =LayoutDirection.Vertical` |

⚠️ **`GroupContainer` has no `OnSelect` — it cannot be clicked.** This is a common dead end when building card UI: the container lays out perfectly but tapping it does nothing.

- **Clickable cards:** Use `ModernCard` instead — it has `OnSelect` and is designed for this.
- **Clickable non-card areas:** Overlay a transparent `Button` or `Rectangle` (both have `OnSelect`) on top of the container at the same position and size. If applicable, set the Appearance property to transparent; otherwise set `Fill: =RGBA(0,0,0,0)` and `BorderThickness: =0` to make it invisible.

### Data Display

| Use Case | Control Type | Key Properties |
|----------|--------------|----------------|
| List of items | `Gallery` | Items, TemplateSize, OnSelect |
| Tabular data | `Table` | Items, columns |
| Grid data with editing | `DataGrid` | Items, columns, OnSelect |
| Forms | `Form`, `EntityForm` | DataSource, Item, OnSuccess |

## Common Property Patterns

### Positioning (ManualLayout)

```yaml
Properties:
  X: =100                    # Absolute position
  Y: =50
  Width: =200               # Fixed width
  Height: =40
```

### Responsive Sizing

```yaml
Properties:
  X: =(Parent.Width - Self.Width) / 2    # Center horizontally
  Width: =Parent.Width                    # Full width
  Height: =Parent.Height - Self.Y         # Fill remaining height
```

### Colors

**Rule: Never hardcode colors.** Every color property must reference a `varTheme` token — no `Color.White`, no `RGBA(...)` literals (except `RGBA(0,0,0,0)` for transparent). This is what makes dark mode work.

```yaml
# CORRECT — all colors via varTheme tokens
Fill: =varTheme.surface
Color: =varTheme.textPrimary
FontColor: =varTheme.textSecondary
BorderColor: =varTheme.border

# WRONG — hardcoded colors break dark mode
Fill: =Color.White
FontColor: =RGBA(0, 0, 0, 1)
Fill: =RGBA(240, 240, 240, 1)
```

Available `varTheme` tokens: `background`, `surface`, `surfaceAlt`, `textPrimary`, `textSecondary`, `accent`, `onAccent`, `border`, `success`, `error`, `warning`.

The only allowed hardcoded color: `RGBA(0,0,0,0)` (fully transparent, used when a container should be invisible).

### Button States

```yaml
Properties:
  DisplayMode: =If(isDisabled, DisplayMode.Disabled, DisplayMode.Edit)
  Text: =buttonText
  OnSelect: |-
    =If(condition,
      false,                           # Guard clause - do nothing
      Set(variable, value);            # Execute logic
      Set(anotherVar, anotherValue)
    )
```

## Power Fx Formula Patterns

### State Management

```yaml
# Initialize variables on screen load
OnVisible: |-
  =Set(variable1, "initial value");
  Set(variable2, 0);
  Set(variable3, false)

# Update state on interaction
OnSelect: |-
  =Set(counter, counter + 1);
  Set(status, "updated")
```

### Conditional Logic

```yaml
# Simple conditional
Text: =If(isActive, "Active", "Inactive")

# Nested conditionals
Text: =If(status = "complete",
       "Done!",
       If(status = "pending",
          "In Progress",
          "Not Started"))

# Boolean expressions
Visible: =isEnabled && !isHidden
DisplayMode: =If(gameOver || alreadyPlayed, DisplayMode.Disabled, DisplayMode.Edit)
```

### String Operations

```yaml
# Concatenation
Text: =firstName & " " & lastName
Text: =currentPlayer & " wins!"

# String comparison
## Not equal (empty string)
Visible: =searchText <> ""
## Equal (case-sensitive)
Visible: =selectedOption = "Option1"
```

### Converting date/time values to text

When using format specifiers, always use them in lower case (e.g., `mm` for month, not `MM`)

```yaml

# Convert date to text using the "dddd, mmmm d, yyyy" format (e.g., "Monday, January 1, 2024")
Text: =Text(varDate, "dddd, mmmm d, yyyy")

# Convert current time to text using the "hh:mm:ss" format (e.g., "14:30:00")
Text: =Text(Now(), "hh:mm:ss")
```

### Escaping enum values

Some enum names and/or values need to be escaped with `'` to be parsed correctly in Power Fx.
That is the case if the name or the value contains spaces, special characters, or if it starts with a number. For example:
```yaml
# Using enum values with dots: the enum name is 'ButtonCanvas.Appearance' and it has a value 'Transparent'
- ButtonCanvas1:
    Control: Button
    Properties:
      Appearance: ='ButtonCanvas.Appearance'.Transparent

# Using enum values that start with a number: the enum name is 'DecimalPrecision' and it has a value '2'
- NumberInput1:
    Control: ModernNumberInput
    Properties:
      Precision: =DecimalPrecision.'2'
```

### Escaping option set values

Some option set names and values need to be escaped with `'` to be parsed correctly in Power Fx. That is the case if
the name or the value contains spaces, special characters, or if it starts with a number. For example:
```yaml
# Using option set values with spaces: the option set name is 'Account Status' and it has a value 'Active'
- galItemsGallery:
    Control: Gallery
    Properties:
      Items: =Filter(Accounts, 'Account Status' = 'Account Status'.Active)

# Using option set with special characters
- lblDueDate:
    Control: ModernText
    Properties:
      Text: =ThisItem.DueDate
      Visible: =ThisItem.Status = 'Status (Assignments)'.Active
```

## Layout Strategies

### Manual Grid Layout

For precise control (e.g., game boards, forms):

```yaml
- Container:
    Control: GroupContainer
    Variant: ManualLayout
    Properties:
      X: =100
      Y: =100
      Width: =300
      Height: =300
    Children:
      - Button1:
          Control: Button
          Properties:
            X: =0
            Y: =0
            Width: =90
            Height: =90
```

**Pattern:** Calculate positions as `(size * index) + (spacing * index)`

### Auto Layout (Responsive)

For flexible, responsive designs:

```yaml
- Container:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      LayoutDirection: =LayoutDirection.Horizontal
      LayoutAlignItems: =LayoutAlignItems.Center
      LayoutJustifyContent: =LayoutJustifyContent.SpaceBetween
      LayoutGap: =16
      PaddingTop: =8
      PaddingBottom: =8
    Children:
      - Button1:
          Properties:
            FillPortions: =1    # Takes proportional space, change for relative proportions within a container
```

**Key Learnings:**

1. **Dynamic Gallery Height:** Use `Height: =CountRows(Self.AllItems) * Self.TemplateHeight`
2. **Enable Container Scrolling:** Set `LayoutOverflowY: =LayoutOverflow.Scroll`
3. **AutoLayout Child Properties:** Children have `AlignInContainer`, `FillPortions`, `LayoutMinWidth/Height`, `LayoutMaxWidth/Height`
4. **Pure AutoLayout:** Don't mix ManualLayout inside AutoLayout containers
5. **FillPortions Required for Fixed-Size Children:** Every child of an AutoLayout container must set `FillPortions: =0` if it has a fixed `Width`/`Height`. Without this, the container silently overrides the fixed size you set.
6. **Children of vertical AutoLayout don't auto-stretch horizontally:** Without `LayoutAlignItems: =LayoutAlignItems.Stretch` on the parent OR `Width: =Parent.Width` on each child, children collapse to their content width instead of spanning the full screen.
7. **Children of vertical AutoLayout don't auto-fill vertically:** Without `FillPortions: =1`, a child shrinks to fit its content. Any child that should fill remaining vertical space (e.g. the scrollable middle of a screen) must explicitly set `FillPortions: =1`.

### Mobile App Shell (Fixed Header + Scrollable Content + Fixed Footer)

The most common mobile layout pattern. Getting this wrong causes content to pile up at the top, bleed under the footer, or not span the full screen width.

```yaml
- conRoot:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      LayoutDirection: =LayoutDirection.Vertical
      LayoutAlignItems: =LayoutAlignItems.Stretch   # children stretch to full width automatically
      LayoutGap: =0
      Width: =Parent.Width
      Height: =Parent.Height
    Children:
      - conNavBar:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Height: =64
            FillPortions: =0        # fixed height — must not fill remaining space
            LayoutDirection: =LayoutDirection.Horizontal
            LayoutAlignItems: =LayoutAlignItems.Center
            LayoutJustifyContent: =LayoutJustifyContent.SpaceBetween
      - conContent:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            FillPortions: =1        # fills ALL remaining space between nav and bottom bar
            LayoutDirection: =LayoutDirection.Vertical
            LayoutAlignItems: =LayoutAlignItems.Stretch
            # DO NOT add LayoutOverflowY: Scroll here if the content is a Gallery.
            # Gallery controls handle their own scrolling. Adding scroll to the parent
            # creates a visible gray scroll track overlaid on gallery rows.
            # Only use LayoutOverflowY: Scroll on form screens (stacked text inputs/comboboxes).
      - conBottomBar:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Height: =60
            FillPortions: =0        # fixed height — must not fill remaining space
            LayoutDirection: =LayoutDirection.Horizontal
            LayoutAlignItems: =LayoutAlignItems.Center
            LayoutJustifyContent: =LayoutJustifyContent.SpaceBetween
```

**The three rules that make this work:**
- Root must have `Width: =Parent.Width`, `Height: =Parent.Height`, and `LayoutAlignItems: =LayoutAlignItems.Stretch`
- Fixed bars (top/bottom) must have explicit `Height` **and** `FillPortions: =0`
- The content section must have `FillPortions: =1` — this is the only thing that fills the space between the two bars

### Gallery Row Pattern

Standard row: 72–80px tall for multi-line content (title + subtitle), 56px for single-line. Always include a thin separator between rows.

```yaml
- galItems:
    Control: Gallery
    Variant: Vertical
    Properties:
      Items: =colItems
      TemplateSize: =76       # row height + separator
      TemplatePadding: =0
      FillPortions: =1
    Children:
      - conRow:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            LayoutDirection: =LayoutDirection.Horizontal
            LayoutAlignItems: =LayoutAlignItems.Center
            LayoutJustifyContent: =LayoutJustifyContent.SpaceBetween
            PaddingLeft: =16
            PaddingRight: =16
            Height: =72
      - recSeparator:           # thin divider between rows
          Control: Rectangle
          Properties:
            Fill: =varTheme.border
            Height: =1
            Y: =75              # pinned to bottom of template
```

Text inside rows must use `AutoHeight: =false` with fixed `Height` to prevent rows from expanding unpredictably. Set `Overflow: =Overflow.Hidden` to truncate rather than wrap.

### ModernCombobox Height Constraint

`ModernCombobox` does not reliably respect a `Height` property. Wrap it in a container with a fixed height instead:

```yaml
- conComboWrapper:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Height: =44
      FillPortions: =0           # or FillPortions: =1 for full-width
      LayoutDirection: =LayoutDirection.Vertical
      Fill: =RGBA(0,0,0,0)
    Children:
      - cmbMyCombo:
          Control: ModernCombobox
          Properties:
            Items: =myCollection
            FillPortions: =1     # fills the 44px wrapper
```

### Gallery Empty State

Every gallery needs a visible empty state. Place it as a sibling of the gallery and use `FillPortions: =1` on both, toggling `Visible` so exactly one occupies the slot at a time — never use `FillPortions: =0` on the empty state, or it will push the bottom nav off screen.

```yaml
- galItems:
    Control: Gallery
    Properties:
      FillPortions: =1
      Visible: =CountRows(galItems.AllItems) > 0    # ⚠️ hide when empty so empty state fills the slot
      ...
- conEmptyState:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Visible: =CountRows(galItems.AllItems) = 0
      FillPortions: =1                              # ⚠️ must be 1, not 0 — takes the same slot as the gallery
      LayoutDirection: =LayoutDirection.Vertical
      LayoutAlignItems: =LayoutAlignItems.Center
      LayoutJustifyContent: =LayoutJustifyContent.Center
      Fill: =RGBA(0,0,0,0)
      LayoutGap: =12
    Children:
      - btnEmptyIcon:
          Control: Button
          Properties:
            Appearance: ='ButtonCanvas.Appearance'.Transparent
            Layout: ='ButtonCanvas.Layout'.IconOnly
            Icon: ="InboxEmpty"      # or a contextually appropriate Fluent icon
            FontColor: =varTheme.textSecondary
            Height: =56
            Width: =56
            DisplayMode: =DisplayMode.View
      - txtEmptyHeading:
          Control: ModernText
          Properties:
            Text: ="Nothing here yet"    # replace with context-specific copy
            Size: =16
            FontWeight: =FontWeight.Semibold
            Color: =varTheme.textSecondary
            AutoHeight: =true
      - txtEmptySubtext:
          Control: ModernText
          Properties:
            Text: ="Items you add will appear here"
            Size: =13
            Color: =varTheme.textSecondary
            AutoHeight: =true
```

### Navigation Active State

The bottom nav item for the current screen must be visually distinct. Use a conditional color formula on each nav button:

```yaml
# On the Dashboard screen's bottom nav Home button:
FontColor: =varTheme.accent        # active — this screen

# On the Dashboard screen's bottom nav History button:
FontColor: =varTheme.textSecondary # inactive — other screen
```

**Rule:** The button whose `OnSelect` navigates to the current screen gets `varTheme.accent`; all others get `varTheme.textSecondary`. This must be applied consistently — don't let different screens show different items as active for the same destination.

### Icon Usage

Fluent icons are available on `Button` controls via the `Icon` property. Use them to improve scannability and reduce reliance on text alone.

```yaml
- btnAction:
    Control: Button
    Properties:
      Layout: ='ButtonCanvas.Layout'.IconBefore    # icon left of text
      Icon: ="Add"                                 # Fluent icon name (PascalCase string)
      IconStyle: ='ButtonCanvas.IconStyle'.Filled  # or Outline for secondary actions
      Text: ="Add Item"
      Height: =44

# Icon-only buttons (nav, toolbar):
- btnClose:
    Control: Button
    Properties:
      Layout: ='ButtonCanvas.Layout'.IconOnly
      Icon: ="Dismiss"
      Height: =44
      Width: =44
      Appearance: ='ButtonCanvas.Appearance'.Transparent
```

**Confirmed valid Fluent icon names** (verified to render in Power Apps Canvas):

`Add`, `Dismiss`, `ChevronLeft`, `ChevronRight`, `ArrowLeft`, `Search`, `Settings`, `Home`, `History`, `CheckmarkCircle`, `Edit`, `Delete`, `Filter`, `MoreHorizontal`, `Person`, `Calendar`, `Warning`, `Info`, `InboxEmpty`, `WeatherSunny`, `Moon`, `People`, `Organization`, `PeopleSearch`.

⚠️ **Invalid icon names silently render as a placeholder circle.** Never guess icon names. Only use names from the confirmed list above or from `list_controls` output. Do NOT use: `WeatherMoon`, `Dashboard`, `Board`, `Projects`, `Team`, `Kanban`, `Analytics` — these do not exist in Power Apps Canvas.

**Common tab navigation icon mapping** (use these for bottom nav bars):

| App concept | Use this icon |
|-------------|--------------|
| Home / Dashboard / Overview | `Home` |
| Directory / People / Members | `People` |
| Org Chart / Hierarchy | `Organization` |
| Search | `Search` |
| Profile / Account | `Person` |
| Settings / Config | `Settings` |
| History / Log / Activity | `History` |
| Calendar / Schedule | `Calendar` |
| Tasks / To-do list | `CheckmarkCircle` |
| Add / Create | `Add` |
| Notifications / Alerts | `Warning` |
| More / Overflow | `MoreHorizontal` |

**Rule:** Every button that navigates or performs a primary action should have an icon. Icon-only buttons must always have `Height` and `Width` set explicitly (minimum 44px).

### Screen Transitions

Use transitions consistently — mixing them randomly makes the app feel unpolished:

| Situation | Transition |
|-----------|-----------|
| Moving between top-level sections (e.g. Dashboard → History) | `ScreenTransition.Fade` |
| Navigating deeper (e.g. list → detail) | `ScreenTransition.Cover` |
| Navigating back | `ScreenTransition.UnCover` |
| Returning to same screen (e.g. nav button for current screen) | `ScreenTransition.None` |

### Spacing System

Use a consistent spacing scale based on a 4px unit. Do not use arbitrary values like 6, 10, 14, 18, 20.

| Token | Value | Use |
|-------|-------|-----|
| xs | 4px | Icon gaps, tight internal spacing |
| sm | 8px | Between related elements |
| md | 16px | Section padding, standard gaps |
| lg | 24px | Between sections |
| xl | 32px | Large section separation |
| xxl | 48px | Hero spacing |

**In practice:** `PaddingLeft/Right` on screen-level containers → 16px. `LayoutGap` between cards → 12–16px. `PaddingTop/Bottom` inside cards → 16–20px. Gap between label and value → 4–8px.

### Elevation System

Don't use the same shadow on everything. Match shadow weight to the element's visual layer:

| Level | Property | Use |
|-------|----------|-----|
| 0 | No shadow | Flat elements on the same surface (rows, inline labels) |
| 1 | `DropShadow.Semilight` | Cards resting on a background |
| 2 | `DropShadow.Regular` | Nav bars, bottom bars, sticky headers |
| 3 | `DropShadow.Heavy` | Modals, bottom sheets, critical overlays |

### Expanded Theme System

The base `varTheme` record should include semantic color tokens beyond the minimum. Add these to `App.OnStart`:

```yaml
# In App.OnStart, expand the theme record:
Set(varTheme,
  If(varDarkMode,
    {
      background:    RGBA(18, 18, 18, 1),
      surface:       RGBA(30, 30, 30, 1),
      surfaceAlt:    RGBA(40, 40, 40, 1),    # nested cards, alternate rows
      textPrimary:   RGBA(240, 240, 240, 1),
      textSecondary: RGBA(160, 160, 160, 1),
      accent:        RGBA(0, 200, 177, 1),
      onAccent:      RGBA(18, 18, 18, 1),    # text/icons ON accent-colored backgrounds
      border:        RGBA(255, 255, 255, 0.08),  # subtle dividers
      success:       RGBA(52, 199, 89, 1),
      error:         RGBA(255, 69, 58, 1),
      warning:       RGBA(255, 159, 10, 1)
    },
    {
      background:    RGBA(245, 245, 245, 1),
      surface:       RGBA(255, 255, 255, 1),
      surfaceAlt:    RGBA(238, 238, 238, 1),
      textPrimary:   RGBA(18, 18, 18, 1),
      textSecondary: RGBA(100, 100, 100, 1),
      accent:        RGBA(0, 168, 150, 1),
      onAccent:      RGBA(255, 255, 255, 1),
      border:        RGBA(0, 0, 0, 0.08),
      success:       RGBA(40, 167, 69, 1),
      error:         RGBA(220, 53, 69, 1),
      warning:       RGBA(255, 140, 0, 1)
    }
  )
);
```

Use `varTheme.onAccent` for any text or icon placed on an accent-colored background. Use `varTheme.border` for separator lines and subtle card outlines. Use `varTheme.success/error/warning` for status badges, validation feedback, and alert banners.

## Event Handling Patterns

### Guard Clauses

```yaml
OnSelect: |-
  =If(gameOver || pos1 <> "",
    false,                      # Do nothing if condition met
    Set(pos1, currentPlayer);   # Otherwise execute logic
    UpdateGameState()
  )
```

### Sequential Operations

```yaml
OnSelect: |-
  =Set(pos1, currentPlayer);
  Set(gameOver, CheckWinCondition());
  Set(currentPlayer, If(currentPlayer = "X", "O", "X"))
```

## Named Formulas (NFs) and User Defined Functions (UDFs)

Define reusable logic in `App.Formulas`. This is ideal for constants, complex calculations, 
or any logic that needs to be shared across multiple controls or screens.

```yaml
App:
  Properties:
    Formulas: |-
      =// Named constants
      MaxItems = 100;
      ColorPrimary = RGBA(52, 120, 246, 1);

      // Functions with parameters
      GetStatusColor(status: Text): Color =
        If(
          status = "complete", Color.Green,
          status = "pending", Color.Yellow,
          Color.Gray
        );

      TogglePlayer(current: Text): Text =
        If(current = "X", "O", "X");
```

**Benefits:** Maintainability, readability, consistency, performance

## Best Practices

### App Configuration
- ✅ Set `App.StartScreen` to the initial landing screen so the app always opens on the intended screen

### State Management
- ✅ Initialize all variables in `OnVisible`
- ✅ Use descriptive variable names
- ✅ Keep state updates sequential with semicolons

### Formula Design
- ✅ Use guard clauses to prevent invalid operations
- ✅ Keep formulas readable with proper indentation
- ❌ Don't create deeply nested If statements

### Layout
- ✅ Use ManualLayout for precise, fixed layouts
- ✅ Use AutoLayout for responsive, flexible layouts
- ✅ Use pure AutoLayout for scrollable screens
- ✅ Set `LayoutOverflowY: =LayoutOverflow.Scroll` on scrollable containers
- ✅ Set dynamic gallery heights: `Height: =CountRows(Self.AllItems) * Self.TemplateHeight`
- ✅ Set `AutoHeight: =true` on most Text labels so they expand with content, or if intended as one line, so they don't show scrollbars
- ✅ Root screen container must always have `Width: =Parent.Width`, `Height: =Parent.Height`, and `LayoutAlignItems: =LayoutAlignItems.Stretch`
- ✅ Every interactive element (Button, etc.) must have an explicit `Height` of at least 44px
- ✅ Fixed-height children in AutoLayout (nav bars, footers) must set `FillPortions: =0`
- ✅ Scrollable content sections must set `FillPortions: =1` to fill remaining space
- ✅ Nav bars and bottom bars must use identical `Height`, padding, and structure on every screen
- ❌ Don't mix ManualLayout inside AutoLayout containers
- ❌ Don't create nested scrollbars
- ❌ Don't leave children of a vertical AutoLayout without either `Width: =Parent.Width` or a parent with `LayoutAlignItems: Stretch` — they will collapse to content width

### Control Selection
- ✅ Use ListControls tool to discover options
- ✅ Use DescribeControl tool to verify properties
- ❌ Don't guess at property names

### Validation
- ✅ Use compile_canvas tool to validate directory
- ✅ Validate after major changes
- ❌ Don't skip validation until the end

### Data
If the app you're building requires any references to external data sources, temporarily use `ClearCollect` in the App.OnStart property to populate collections with mock data. 

## Common Property Reference

**Positioning:**
- `X`, `Y` - Position (absolute in ManualLayout)
- `Width`, `Height` - Size
- `Align` - Text alignment (horizontal)
- `VerticalAlign` - Text alignment (vertical)

**Styling:**
- `Fill` - Background color
- `FontColor` - Text color
- `BasePaletteColor` - Button color theme
- `Size` - Font size
- `FontWeight` - Font weight (Bold, Semibold, Normal)

**Behavior:**
- `DisplayMode` - Edit, View, Disabled
- `Visible` - Boolean visibility
- `OnSelect` - Click handler
- `OnVisible` - Screen load handler

**Layout (AutoLayout):**
- `LayoutDirection` - Horizontal or Vertical
- `LayoutAlignItems` - Center, Start, End, Stretch
- `LayoutJustifyContent` - Center, SpaceBetween, Start, End
- `LayoutGap` - Spacing between items
- `LayoutOverflowY` - Vertical overflow (Scroll for scrollable containers)
- `FillPortions` - Proportional sizing
- `PaddingTop/Bottom/Left/Right` - Container padding

## Troubleshooting

- **Formula doesn't update UI:** Ensure you're using `Set()` to update variables
- **Button text is too small:** Buttons don't support `Size` property - make button larger
- **Variables reset unexpectedly:** Variables are screen-scoped - use `OnVisible` to initialize
- **Layout doesn't look right:** Check if you're mixing ManualLayout and AutoLayout
- **Validation fails with "Unknown property":** Use describe_control tool to see valid properties
- **Content piles up at top / empty space before footer:** Content containers missing `FillPortions: =1` — they shrink to content height instead of filling available space
- **Controls don't span full screen width:** Either add `Width: =Parent.Width` to each child, or add `LayoutAlignItems: =LayoutAlignItems.Stretch` to the parent vertical container
- **Button text is clipped:** Button `Height` is too small for the font size — set explicit `Height` of at least `FontSize * 2.5` (minimum 44px for any interactive element)
- **Navigation elements shift position between screens:** Nav bars across screens must use identical `Height`, `PaddingLeft`, `PaddingRight`, and child structure — specify this once in the plan and copy it exactly to every screen
- **ModernCombobox renders too tall:** `ModernCombobox` does not reliably respect a `Height` property — do not set `Height` on it. Instead wrap it in a `GroupContainer` with `FillPortions: =0` and a fixed `Height` to constrain the space it occupies in the layout.
- **Gallery does not span full width:** Gallery controls do not automatically stretch to fill their parent even when `LayoutAlignItems: Stretch` is set on the parent. Always set `Width: =Parent.Width` explicitly on every Gallery control.
- **Phantom scrollbar indicators in gallery rows:** Set `ShowScrollbar: =false` on the Gallery control. Row containers inside the gallery must not have `LayoutOverflowY: Scroll` — only the gallery itself handles scrolling.
- **Stat cards / cards grow to fill entire screen height:** The row container holding stat cards must have an explicit `Height` (e.g. `Height: =96`). Without it, a `FillPortions: =1` sibling causes the card row to expand to fill all remaining space.
- **Nav bar icons not right-justified:** Do not use `LayoutJustifyContent: SpaceBetween` with `FillPortions` on `ModernText` — it is unreliable. Use an invisible spacer `GroupContainer` with `FillPortions: =1` between the title and the action buttons instead. Also ensure `Width: =Parent.Width` is set on the nav bar container itself.
- **Nav bar title and icons clipped at top of screen:** The nav bar sits flush against the top edge of the canvas with no safe area. Add a thin `conSafeAreaTop` GroupContainer (`Height: =8`, `FillPortions: =0`, same `Fill` as the nav bar) as the first child of the root container, before the nav bar. Do NOT add PaddingTop to the nav bar itself — with `LayoutAlignItems: Center` that shrinks the content area below button height and causes overflow.
- **Empty state pushes bottom nav off screen:** An empty state sibling with `FillPortions: =0` adds height on top of the gallery's `FillPortions: =1` space when both are in the layout simultaneously. Set the empty state to `FillPortions: =1` and add `Visible: =CountRows(gallery.AllItems) > 0` to the gallery so exactly one of them occupies that slot at a time.
- **Nav bar title not pushing icons to the right:** `AutoHeight: =true` on a `ModernText` inside a horizontal AutoLayout can interfere with `FillPortions: =1` width distribution. Set `AutoHeight: =false` and give the title an explicit `Height` matching the nav bar, or wrap it in a `GroupContainer` with `FillPortions: =1` instead.
- **Thin gray scrollbar bars overlaid on gallery rows:** The content container wrapping the gallery has `LayoutOverflowY: =LayoutOverflow.Scroll`. Remove it. Gallery controls scroll themselves — nesting a Gallery inside a scroll container produces a phantom scroll track that renders as gray strips on every row. Only use `LayoutOverflowY: Scroll` on containers holding form fields, never on containers holding a Gallery.
- **Filter/toolbar row is enormous (100px+ tall):** Do not use `LayoutAlignItems: =LayoutAlignItems.Stretch` on a horizontal filter row — it causes child wrappers to ignore their `Height` property and expand to fill the container. Use `LayoutAlignItems: =LayoutAlignItems.Center` instead, and set an explicit `Height` on the row container itself (e.g. `Height: =60`).
- **Icon renders as a placeholder circle:** The icon name is not valid in Power Apps Canvas. Only use confirmed icon names from the list in this guide. Common invalid names: `Dashboard`, `Board`, `Projects`, `Team`, `WeatherMoon`, `Kanban` — replace with valid alternatives (`Home`, `MoreHorizontal`, `CheckmarkCircle`, `People`, `Moon`, etc.).
- **Border/outline visible around nav bar or containers:** GroupContainer controls default to a visible border style. Always set `BorderStyle: =BorderStyle.None` explicitly on nav bars, bottom bars, and any container that should appear borderless.
- **Bottom nav tab labels too small:** `FontSize: =11` is the minimum readable size — use `FontSize: =12` or larger for tab labels. Using `IconAbove` layout with 52px button height gives enough room for icon + 12px label without clipping.

## Implementation Workflow

1. **list_controls** — required before planning layout; know what exists before writing any YAML
2. **describe_control** — verify property names and variants for each control you plan to use
3. **Draft screen structure** — sketch the container/control hierarchy before filling in properties
4. **Write properties and formulas** — positioning, colors, state, event handlers
5. **Validate with compile_canvas** — catch errors early; don't wait until the end
6. **Fix errors** — use describe_control to confirm valid property names before guessing
7. **Iterate** — validate after each meaningful change until the screen compiles clean