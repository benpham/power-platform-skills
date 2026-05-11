# Canvas App Component Library

Pre-validated YAML patterns for the most common Canvas App UI components. The planner
selects components from this library and embeds their YAML in the plan's Shared Component
YAML section. Screen builders copy that YAML verbatim, substituting only the values
explicitly called out in comments.

**Substitution convention:** Replace `[PLACEHOLDER]` values. Do not change anything else —
especially not Heights, FillPortions, or structural properties.

**BorderStyle convention:** Every `GroupContainer` at every nesting level must include `BorderStyle: =BorderStyle.None` unless you explicitly want a visible border. The platform renders a visible border by default. A missing `BorderStyle: None` on any inner container — text wrappers, row content areas, nav action groups — renders as a visible `|` line or rectangular outline that makes the layout look broken. Every template in this library includes `BorderStyle: None` on all containers; copy them exactly.

**Color convention:** All color references use `varTheme` fields from the expanded theme
system. The app's `App.OnStart` must initialise `varTheme` with all tokens:
`textPrimary`, `textSecondary`, `accent`, `onAccent`, `border`, `surface`, `surfaceAlt`,
`background`, `success`, `error`, `warning`.

## Layout Rules (read before writing any YAML)

These rules govern every screen. Violations produce collapsed, narrow, or misaligned layouts.

### Rule 1 — Width does not propagate automatically

`LayoutAlignItems: Stretch` on a vertical container stretches its **direct children** to full width. It does NOT cascade deeper. Every vertical container in the chain must also have `LayoutAlignItems: Stretch`, or its children must have `Width: =Parent.Width`.

```
# Wrong — conField children collapse to content width
conScrollContent  (Stretch ✓)
  conField        (no Stretch ✗) ← width breaks here
    inpField      (narrow)

# Correct — Stretch at every level
conScrollContent  (Stretch ✓)
  conField        (Stretch ✓, Width: =Parent.Width ✓)
    inpField      (Width: =Parent.Width ✓)
```

**Rule:** Every vertical `GroupContainer` must have `LayoutAlignItems: Stretch` AND `Width: =Parent.Width` unless it has a specific reason to be narrower.

### Rule 2 — FillPortions controls the FILL axis only

In a **vertical** container: `FillPortions` controls vertical space. Width is controlled by `LayoutAlignItems: Stretch` or `Width: =Parent.Width`.  
In a **horizontal** container: `FillPortions` controls horizontal space. Height is controlled by `LayoutAlignItems: Stretch` or explicit `Height`.

`FillPortions: =0` = take your natural/fixed size on the fill axis. Use for fixed-height bars.  
`FillPortions: =1` = fill remaining space on the fill axis. Use for scrollable content areas.

### Rule 3 — Every screen wraps in conRoot

```yaml
- conRoot:
    Variant: AutoLayout
    Properties:
      Height: =Parent.Height
      Width: =Parent.Width
      LayoutDirection: =LayoutDirection.Vertical
      LayoutAlignItems: =LayoutAlignItems.Stretch
      LayoutGap: =0
```

Without this wrapper, content does not fill the screen and nothing aligns correctly.

### Rule 4 — Buttons need explicit Height

Buttons do not auto-size usefully. Always set `Height` explicitly:
- Interactive / tappable buttons: minimum `Height: =44`
- Footer action buttons: `Height: =48`  
- Nav bar icon buttons: `Height: =44`, `Width: =44`
- Bottom nav tab buttons: `Height: =52`

A button with no explicit Height renders at an arbitrary small size and clips its text/icon.

---

**ToggleTheme convention:** Define a `ToggleTheme()` named formula in `App.Formulas` that
sets `varDarkMode` and rebuilds `varTheme`. All dark-mode toggle buttons call
`=ToggleTheme()` — never inline the full Set() chain in a button's OnSelect.

---

## Navigation

### Top Nav Bar

Use on every main screen (not detail/modal screens). Fixed 64px height.

⚠️ `Width: =Parent.Width` is required — without it the nav bar may not span the full screen and icon positioning breaks.
⚠️ Do NOT use `LayoutJustifyContent: SpaceBetween` with `FillPortions` on `ModernText` — it is unreliable. Use an invisible spacer container with `FillPortions: =1` between the title and actions instead.

Substitutions: `[SCREEN_TITLE]` — the title text for this screen.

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
            FillPortions: =1       # fills space between left edge and actions — never use FillPortions: =0 here
            Overflow: =Overflow.Hidden   # NAV TITLE ONLY — truncates long titles; NEVER use on content, greeting, or body text
      - conNavActions:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =0
            BorderStyle: =BorderStyle.None   # required — prevents a visible border appearing as a "|" separator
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

Use on detail and modal screens (Profile, Edit, Add) instead of the Top Nav Bar. No bottom tab bar on these screens.

Substitutions: `[SCREEN_TITLE]`, `[BACK_TARGET]` screen name, `[BACK_TRANSITION]` (usually `ScreenTransition.UnCover`).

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

### Bottom Tab Bar

Use on all main screens. Fixed 64px height. Copy the full component and change only the `FontColor` of the active tab to `=varTheme.accent`; all others use `=varTheme.textSecondary`.

Substitutions: per-tab `[TAB_LABEL]`, `[TAB_ICON]`, `[TAB_SCREEN]`, and `[TAB_TRANSITION]`. Set `FontColor: =varTheme.accent` on the active tab for this screen; `=varTheme.textSecondary` on all others.

```yaml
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
      - btnTab1:
          Control: Button
          Properties:
            Text: ="[TAB_LABEL]"
            Icon: ="[TAB_ICON]"
            Layout: ='ButtonCanvas.Layout'.IconAbove
            IconStyle: ='ButtonCanvas.IconStyle'.Filled
            Appearance: ='ButtonCanvas.Appearance'.Transparent
            FontColor: =varTheme.accent        # active on this screen
            FontSize: =12
            Height: =52
            FillPortions: =1
            OnSelect: =Navigate([TAB_SCREEN], [TAB_TRANSITION])
      - btnTab2:
          Control: Button
          Properties:
            Text: ="[TAB_LABEL]"
            Icon: ="[TAB_ICON]"
            Layout: ='ButtonCanvas.Layout'.IconAbove
            IconStyle: ='ButtonCanvas.IconStyle'.Outline
            Appearance: ='ButtonCanvas.Appearance'.Transparent
            FontColor: =varTheme.textSecondary  # inactive
            FontSize: =12
            Height: =52
            FillPortions: =1
            OnSelect: =Navigate([TAB_SCREEN], [TAB_TRANSITION])
      - btnTab3:                               # remove this block if only 2 tabs
          Control: Button
          Properties:
            Text: ="[TAB_LABEL]"
            Icon: ="[TAB_ICON]"
            Layout: ='ButtonCanvas.Layout'.IconAbove
            IconStyle: ='ButtonCanvas.IconStyle'.Outline
            Appearance: ='ButtonCanvas.Appearance'.Transparent
            FontColor: =varTheme.textSecondary  # inactive
            FontSize: =12
            Height: =52
            FillPortions: =1
            OnSelect: =Navigate([TAB_SCREEN], [TAB_TRANSITION])
```

---

## Page Sections

### Welcome / Hero Section

Use at the top of dashboard and home screens — below the Top Nav Bar, above stat cards or content. Provides a greeting and brief context.

⚠️ `FillPortions: =0` with explicit `Height` is **required** — this section must never use `FillPortions: =1`. If it does, it expands to fill the entire screen and pushes all stat cards and content below the visible area.
⚠️ `AutoHeight: =true` on text children — the greeting text must never have `Overflow: Hidden`. Use `AutoHeight: true` so long names display fully without truncation.
⚠️ No `DropShadow` — this is a content band, not a floating bar. Shadows here visually conflict with the nav bar shadow above and stat cards below.

Substitutions: `[GREETING_FORMULA]` (e.g. `="Good morning, " & User().FullName`), `[SUBTEXT]`.

```yaml
- conWelcome:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.surfaceAlt
      FillPortions: =0          # MUST be 0 — never FillPortions: =1 on a hero section
      Height: =112
      Width: =Parent.Width
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Vertical
      LayoutAlignItems: =LayoutAlignItems.Stretch
      LayoutJustifyContent: =LayoutJustifyContent.Center
      LayoutGap: =4
      PaddingLeft: =20
      PaddingRight: =20
      PaddingTop: =16
      PaddingBottom: =16
    Children:
      - txtWelcomeGreeting:
          Control: ModernText
          Properties:
            Text: =[GREETING_FORMULA]
            Size: =22
            FontWeight: =FontWeight.Bold
            Color: =varTheme.textPrimary
            AutoHeight: =true     # NEVER AutoHeight: false or Overflow: Hidden on greeting text
      - txtWelcomeSubtext:
          Control: ModernText
          Properties:
            Text: ="[SUBTEXT]"
            Size: =14
            Color: =varTheme.textSecondary
            AutoHeight: =true
```

**Dashboard layout architecture** — the vertical stacking order in `conRoot` for a dashboard screen:

```
conRoot (Vertical, LayoutAlignItems: Stretch)
  conNavBar        FillPortions: =0  Height: =64   ← sticky top bar
  conWelcome       FillPortions: =0  Height: =112  ← greeting, never FillPortions: =1
  conStatRow       FillPortions: =0  Height: =112  ← stat cards, never FillPortions: =1
  txtSectionLabel  FillPortions: =0  AutoHeight: true  ← section header
  galContent       FillPortions: =1  ← the ONLY FillPortions: =1 element; gallery scrolls itself
  conBottomNav     FillPortions: =0  Height: =64   ← sticky bottom bar
```

Exactly one element — the gallery — uses `FillPortions: =1`. Every other section is `FillPortions: =0` with an explicit `Height`. This is the only layout that keeps all sections visible simultaneously.

---

## Lists & Galleries

### Gallery Row — With Avatar

Use for person/entity lists.

⚠️ Gallery controls do NOT automatically stretch to full width even when the parent has `LayoutAlignItems: Stretch`. Always set `Width: =Parent.Width` explicitly on the Gallery control. Also always set `ShowScrollbar: =false` to prevent phantom scrollbar indicators appearing in rows.

The parent Gallery must be configured as follows — copy this first, then add the row children:

```yaml
- galItems:
    Control: Gallery
    Variant: Vertical
    Properties:
      Items: =[DATA_SOURCE]
      Width: =Parent.Width          # required — gallery does not auto-stretch
      FillPortions: =1
      Visible: =CountRows(galItems.AllItems) > 0
      TemplateSize: =80
      TemplatePadding: =0
      ShowScrollbar: =false         # required — prevents phantom scrollbar indicators
      Fill: =RGBA(0,0,0,0)
      OnSelect: =[ON_SELECT_FORMULA]
```

Substitutions: `[NAME_FIELD]`, `[LINE2_FIELD]`, `[BADGE_FIELD]` (or remove badge block).

```yaml
# Row template children (place inside the Gallery above):
- conRow:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.surface
      Height: =72
      Width: =Parent.Width
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Horizontal
      LayoutAlignItems: =LayoutAlignItems.Center
      PaddingLeft: =16
      PaddingRight: =16
      LayoutGap: =12
    Children:
      - avRowPhoto:
          Control: Avatar
          Properties:
            Name: =[NAME_FIELD]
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
            LayoutAlignItems: =LayoutAlignItems.Stretch
            LayoutJustifyContent: =LayoutJustifyContent.Center
            LayoutGap: =2
          Children:
            - lblRowPrimary:
                Control: ModernText
                Properties:
                  Text: =[NAME_FIELD]
                  Size: =15
                  FontWeight: =FontWeight.Semibold
                  Color: =varTheme.textPrimary
                  AutoHeight: =false
                  Height: =22
            - lblRowSecondary:
                Control: ModernText
                Properties:
                  Text: =[LINE2_FIELD]
                  Size: =13
                  Color: =varTheme.textSecondary
                  AutoHeight: =false
                  Height: =20
      - bdgRowStatus:
          Control: Badge
          Properties:
            Content: =[BADGE_FIELD]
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

---

### Gallery Row — Simple

Use for plain text lists with no avatar.

Same Gallery control rules apply — `Width: =Parent.Width` and `ShowScrollbar: =false` required on the parent Gallery (see Gallery Row — With Avatar above for the parent Gallery YAML). Set `TemplateSize: =56` on the parent Gallery.

Substitutions: `[PRIMARY_FIELD]`, `[SECONDARY_FIELD]` (or remove secondary block).

```yaml
# Row template children (place inside the Gallery):
- conSimpleRow:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.surface
      Height: =48
      Width: =Parent.Width
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Horizontal
      LayoutAlignItems: =LayoutAlignItems.Center
      LayoutJustifyContent: =LayoutJustifyContent.SpaceBetween
      PaddingLeft: =16
      PaddingRight: =16
    Children:
      - conSimpleRowText:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =1
            BorderStyle: =BorderStyle.None
            LayoutDirection: =LayoutDirection.Vertical
            LayoutAlignItems: =LayoutAlignItems.Stretch
            LayoutJustifyContent: =LayoutJustifyContent.Center
            LayoutGap: =2
          Children:
            - lblSimplePrimary:
                Control: ModernText
                Properties:
                  Text: =[PRIMARY_FIELD]
                  Size: =15
                  FontWeight: =FontWeight.Semibold
                  Color: =varTheme.textPrimary
                  AutoHeight: =false
                  Height: =22
            - lblSimpleSecondary:            # remove if single-line row
                Control: ModernText
                Properties:
                  Text: =[SECONDARY_FIELD]
                  Size: =12
                  Color: =varTheme.textSecondary
                  AutoHeight: =false
                  Height: =18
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
- recSimpleSeparator:
    Control: Rectangle
    Properties:
      Fill: =varTheme.border
      Height: =1
      Width: =Parent.Width
      Y: =55
```

---

### Gallery Row — Multi-Column (Data Table)

Use for data-dense lists where each row shows 2–3 data columns plus a status indicator and a row-level action button (expense reports, invoices, orders, tickets). Columns use `FillPortions` to proportion width — not equal widths.

**FillPortions ratio:** primary column `3`, secondary column `2`, status column `1` (50/33/17% of the row content area).

Set `TemplateSize: =64` on the parent Gallery (see Gallery Row — With Avatar above for the parent Gallery YAML).

Substitutions: `[COL1_PRIMARY]`, `[COL1_SECONDARY]`, `[COL2_FIELD]`, `[STATUS_FIELD]` (field name), `[ACTION_LABEL]`, `[ACTION_FORMULA]`.

```yaml
# Row template children (place inside the Gallery):
- conDataRow:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.surface
      Width: =Parent.Width
      Height: =56
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Horizontal
      LayoutAlignItems: =LayoutAlignItems.Center
      LayoutGap: =8
      PaddingLeft: =16
      PaddingRight: =12
    Children:
      - conCol1:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =3
            BorderStyle: =BorderStyle.None
            LayoutDirection: =LayoutDirection.Vertical
            LayoutAlignItems: =LayoutAlignItems.Stretch
            LayoutJustifyContent: =LayoutJustifyContent.Center
            LayoutGap: =2
          Children:
            - lblDataPrimary:
                Control: ModernText
                Properties:
                  Text: =[COL1_PRIMARY]
                  Size: =14
                  FontWeight: =FontWeight.Semibold
                  Color: =varTheme.textPrimary
                  AutoHeight: =false
                  Height: =20
            - lblDataSecondary:
                Control: ModernText
                Properties:
                  Text: =[COL1_SECONDARY]
                  Size: =12
                  Color: =varTheme.textSecondary
                  AutoHeight: =false
                  Height: =16
      - conCol2:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =2
            BorderStyle: =BorderStyle.None
            LayoutDirection: =LayoutDirection.Vertical
            LayoutAlignItems: =LayoutAlignItems.Stretch
            LayoutJustifyContent: =LayoutJustifyContent.Center
          Children:
            - lblDataCol2:
                Control: ModernText
                Properties:
                  Text: =[COL2_FIELD]
                  Size: =14
                  Color: =varTheme.textPrimary
                  AutoHeight: =false
                  Height: =20
      - conColStatus:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =1
            BorderStyle: =BorderStyle.None
            LayoutDirection: =LayoutDirection.Vertical
            LayoutJustifyContent: =LayoutJustifyContent.Center
            LayoutAlignItems: =LayoutAlignItems.End
          Children:
            - txtDataStatus:
                Control: ModernText
                Properties:
                  Text: =Upper(ThisItem.[STATUS_FIELD])
                  Size: =11
                  FontWeight: =FontWeight.Semibold
                  Color: |-
                    =Switch(
                      ThisItem.[STATUS_FIELD],
                      "Approved", varTheme.success,
                      "Submitted", varTheme.accent,
                      "Rejected", varTheme.error,
                      "Pending", varTheme.warning,
                      varTheme.textSecondary
                    )
                  AutoHeight: =false
                  Height: =16
      - btnDataAction:
          Control: Button
          Properties:
            Text: ="[ACTION_LABEL]"
            Appearance: ='ButtonCanvas.Appearance'.Secondary
            FontColor: =varTheme.textSecondary
            Height: =32
            Width: =88
            FillPortions: =0
            OnSelect: =[ACTION_FORMULA]
- recDataSeparator:
    Control: Rectangle
    Properties:
      Fill: =varTheme.border
      Height: =1
      Width: =Parent.Width
      Y: =63
```

---

### Empty State

Always use `FillPortions: =1`. The sibling gallery must have `Visible: =CountRows(galName.AllItems) > 0` and `FillPortions: =1` so exactly one of them occupies the slot.

Substitutions: `[ICON_NAME]`, `[HEADING_TEXT]`, `[SUBTEXT]`, `[galName]`.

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

## Filters & Search

### Search Bar

Substitutions: `[PLACEHOLDER_TEXT]`, `[VAR_SEARCH]` (the variable to store search text in).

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
            Placeholder: ="[PLACEHOLDER_TEXT]"
            FillPortions: =1
            Height: =44
            BasePaletteColor: =varTheme.accent
            Fill: =varTheme.surfaceAlt
            Color: =varTheme.textPrimary
            OnChange: =Set([VAR_SEARCH], inpSearch.Text)
```

---

### Combobox Filter Row

⚠️ `ModernCombobox` ignores `Height` — always wrap each one in a fixed-height container.

Substitutions: `[ITEMS_SOURCE]`, `[PLACEHOLDER]`, `[VAR_FILTER]` per combobox. Add or remove combobox blocks for more/fewer filters.

```yaml
- conFilterRow:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.surfaceAlt
      FillPortions: =0
      Height: =60                              # must be explicit — prevents vertical expansion
      Width: =Parent.Width
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Horizontal
      LayoutAlignItems: =LayoutAlignItems.Center  # NOT Stretch — Stretch overrides child Heights
      LayoutGap: =8
      PaddingLeft: =16
      PaddingRight: =16
    Children:
      - conFilter1Wrapper:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =1
            Height: =44
            BorderStyle: =BorderStyle.None
            LayoutDirection: =LayoutDirection.Vertical
            LayoutAlignItems: =LayoutAlignItems.Stretch   # combobox fills wrapper width
          Children:
            - cmbFilter1:
                Control: ModernCombobox
                Properties:
                  Items: =[ITEMS_SOURCE]
                  ItemDisplayText: =ThisItem.Value
                  InputTextPlaceholder: ="[PLACEHOLDER]"
                  FillPortions: =1
                  BasePaletteColor: =varTheme.accent
                  Fill: =varTheme.surface
                  Color: =varTheme.textPrimary
                  OnChange: =Set([VAR_FILTER], If(IsBlank(cmbFilter1.Selected), "All", cmbFilter1.Selected.Value))
      - conFilter2Wrapper:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =1
            Height: =44
            BorderStyle: =BorderStyle.None
            LayoutDirection: =LayoutDirection.Vertical
            LayoutAlignItems: =LayoutAlignItems.Stretch   # combobox fills wrapper width
          Children:
            - cmbFilter2:
                Control: ModernCombobox
                Properties:
                  Items: =[ITEMS_SOURCE]
                  ItemDisplayText: =ThisItem.Value
                  InputTextPlaceholder: ="[PLACEHOLDER]"
                  FillPortions: =1
                  BasePaletteColor: =varTheme.accent
                  Fill: =varTheme.surface
                  Color: =varTheme.textPrimary
                  OnChange: =Set([VAR_FILTER], If(IsBlank(cmbFilter2.Selected), "All", cmbFilter2.Selected.Value))
```

---

## Cards

### Stat Card

Use in horizontal rows for dashboard metrics.

⚠️ Always wrap stat cards in a row container with an explicit `Height` — without it the row grows to fill available vertical space and cards become enormous. Use `Height: =96` for compact cards, `Height: =120` for cards with more content.

```yaml
# Stat card row wrapper — use this as the parent, then put conStatCard blocks inside:
- conStatRow:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =RGBA(0,0,0,0)
      FillPortions: =0
      Height: =96
      Width: =Parent.Width
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Horizontal
      LayoutAlignItems: =LayoutAlignItems.Stretch
      LayoutGap: =12
      PaddingLeft: =16
      PaddingRight: =16
```

Substitutions: `[VALUE_FORMULA]`, `[LABEL_TEXT]`. Each card uses `FillPortions: =1` to share width equally.

```yaml
- conStatCard:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.surface
      FillPortions: =1
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Vertical
      LayoutAlignItems: =LayoutAlignItems.Start
      LayoutGap: =4
      PaddingTop: =16
      PaddingBottom: =16
      PaddingLeft: =16
      PaddingRight: =16
      RadiusTopLeft: =12
      RadiusTopRight: =12
      RadiusBottomLeft: =12
      RadiusBottomRight: =12
      DropShadow: =DropShadow.Semilight
    Children:
      - txtStatValue:
          Control: ModernText
          Properties:
            Text: =[VALUE_FORMULA]
            Size: =28
            FontWeight: =FontWeight.Bold
            Color: =varTheme.accent
            AutoHeight: =true
      - txtStatLabel:
          Control: ModernText
          Properties:
            Text: ="[LABEL_TEXT]"
            Size: =12
            Color: =varTheme.textSecondary
            AutoHeight: =true
```

---

### Info Card

Use for surface-elevated content blocks (settings rows, detail sections).

Substitutions: `[TITLE]`, `[SUBTITLE]` (or remove subtitle block).

```yaml
- conInfoCard:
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
      DropShadow: =DropShadow.Semilight
    Children:
      - conInfoCardText:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =1
            BorderStyle: =BorderStyle.None
            LayoutDirection: =LayoutDirection.Vertical
            LayoutGap: =4
          Children:
            - txtInfoCardTitle:
                Control: ModernText
                Properties:
                  Text: ="[TITLE]"
                  Size: =16
                  FontWeight: =FontWeight.Semibold
                  Color: =varTheme.textPrimary
                  AutoHeight: =true
            - txtInfoCardSubtitle:            # remove if no subtitle needed
                Control: ModernText
                Properties:
                  Text: ="[SUBTITLE]"
                  Size: =13
                  Color: =varTheme.textSecondary
                  AutoHeight: =true
```

---

## Forms

### Form Screen Shell

Every form/detail screen (Add, Edit, View Detail) must use this shell. It places the Back Nav Bar at the top, a scrollable form content area in the middle, and a fixed action footer at the bottom. Without this structure, form fields overflow off screen and the Cancel/Save buttons are unreachable.

⚠️ `conScrollContent` must have `LayoutAlignItems: =LayoutAlignItems.Stretch` — this makes all form field containers inside stretch to full width automatically.
⚠️ Footer buttons use fixed `Width` values (`Width: =120` for Cancel, `Width: =160` for Save) and `FillPortions: =0` — never `FillPortions: =1` for form footer buttons.

Substitutions: `[SCREEN_NAME]`, `[BACK_TARGET]`, `[BACK_TRANSITION]`, `[SCREEN_TITLE]`, `[CANCEL_ACTION]`, `[SAVE_ACTION]`, `[SAVE_LABEL]`.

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
            - conBackNavBar:            # Back Nav Bar from Navigation section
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
                        BorderStyle: =BorderStyle.None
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
            - conScrollContent:
                Control: GroupContainer
                Variant: AutoLayout
                Properties:
                  Fill: =varTheme.background
                  FillPortions: =1                      # fills all space between nav and footer
                  Width: =Parent.Width
                  BorderStyle: =BorderStyle.None
                  LayoutDirection: =LayoutDirection.Vertical
                  LayoutAlignItems: =LayoutAlignItems.Stretch   # ALL form sections fill full width
                  LayoutGap: =0
                  LayoutOverflowY: =LayoutOverflow.Scroll   # OK here — form fields, no Gallery inside
                  PaddingLeft: =16
                  PaddingRight: =16
                  PaddingTop: =16
                  PaddingBottom: =16
                Children:
                  # Place form field components here (Form Field — Text Input, Combobox, etc.)
                  # Each field container will automatically stretch to full width.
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
                  LayoutJustifyContent: =LayoutJustifyContent.End   # right-align buttons
                Children:
                  - btnCancel:
                      Control: Button
                      Properties:
                        Text: ="Cancel"
                        Appearance: ='ButtonCanvas.Appearance'.Secondary
                        FontColor: =varTheme.textSecondary
                        Height: =44
                        Width: =120
                        FillPortions: =0    # fixed width — never FillPortions: =1 for form buttons
                        OnSelect: =[CANCEL_ACTION]
                  - btnSave:
                      Control: Button
                      Properties:
                        Text: ="[SAVE_LABEL]"
                        Appearance: ='ButtonCanvas.Appearance'.Primary
                        FontColor: =varTheme.onAccent
                        Height: =44
                        Width: =160
                        FillPortions: =0    # fixed width — never FillPortions: =1 for form buttons
                        OnSelect: =[SAVE_ACTION]
```

---

### Form Field — Text Input

Substitutions: `[LABEL_TEXT]`, `[PLACEHOLDER_TEXT]`, `[VAR_VALUE]`.

⚠️ `conField` must have `LayoutAlignItems: Stretch` — without it, the label and input collapse to their content width instead of filling the screen.

```yaml
- conField:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =RGBA(0,0,0,0)
      FillPortions: =0
      Width: =Parent.Width
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Vertical
      LayoutAlignItems: =LayoutAlignItems.Stretch   # makes label + input fill full width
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
            Width: =Parent.Width
            BasePaletteColor: =varTheme.accent
            Fill: =varTheme.surfaceAlt
            Color: =varTheme.textPrimary
            OnChange: =Set([VAR_VALUE], inpField.Text)
```

---

### Form Field — Combobox

⚠️ Always wrap `ModernCombobox` — do not set Height on it directly.

Substitutions: `[LABEL_TEXT]`, `[ITEMS_SOURCE]`, `[PLACEHOLDER_TEXT]`, `[VAR_VALUE]`.

```yaml
- conComboField:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =RGBA(0,0,0,0)
      FillPortions: =0
      Width: =Parent.Width
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Vertical
      LayoutAlignItems: =LayoutAlignItems.Stretch   # label + wrapper fill full width
      LayoutGap: =6
    Children:
      - lblComboLabel:
          Control: ModernText
          Properties:
            Text: ="[LABEL_TEXT]"
            Size: =13
            FontWeight: =FontWeight.Semibold
            Color: =varTheme.textSecondary
            AutoHeight: =true
      - conComboWrapper:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Fill: =RGBA(0,0,0,0)
            FillPortions: =0
            Height: =44
            Width: =Parent.Width
            BorderStyle: =BorderStyle.None
            LayoutDirection: =LayoutDirection.Vertical
            LayoutAlignItems: =LayoutAlignItems.Stretch
          Children:
            - cmbField:
                Control: ModernCombobox
                Properties:
                  Items: =[ITEMS_SOURCE]
                  ItemDisplayText: =ThisItem.Value
                  InputTextPlaceholder: ="[PLACEHOLDER_TEXT]"
                  FillPortions: =1
                  BasePaletteColor: =varTheme.accent
                  Fill: =varTheme.surfaceAlt
                  Color: =varTheme.textPrimary
                  OnChange: =Set([VAR_VALUE], If(IsBlank(cmbField.Selected), "", cmbField.Selected.Value))
```

---

### Form Field — Toggle Row

Substitutions: `[LABEL_TEXT]`, `[DESCRIPTION_TEXT]`, `[VAR_BOOL]`.

```yaml
- conToggleRow:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.surface
      FillPortions: =0
      Width: =Parent.Width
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
                  Text: ="[LABEL_TEXT]"
                  Size: =16
                  FontWeight: =FontWeight.Semibold
                  Color: =varTheme.textPrimary
                  AutoHeight: =true
            - txtToggleDesc:
                Control: ModernText
                Properties:
                  Text: ="[DESCRIPTION_TEXT]"
                  Size: =12
                  Color: =varTheme.textSecondary
                  AutoHeight: =true
      - togField:
          Control: Toggle
          Properties:
            Checked: =[VAR_BOOL]
            BasePaletteColor: =varTheme.accent
            Label: =""
            FillPortions: =0
            OnCheck: =Set([VAR_BOOL], true)
            OnUncheck: =Set([VAR_BOOL], false)
```

---

## Actions

### Inline Add Bar

Fixed footer bar with a text input and an icon add button side by side. Use for list screens where users add items inline (shopping lists, task lists, etc.).

⚠️ **Critical UX rule**: `OnChange` fires on focus loss, NOT on each keystroke. The button's `DisplayMode` must check `inp[Name].Text` directly — never check a variable that is only updated in `OnChange`. Without this, the button stays disabled while the user is typing.
⚠️ Add `OnSelect: =Select(btn[Name])` to the input so pressing Enter submits — users expect Enter to work.

Substitutions: `[INP_NAME]`, `[BTN_NAME]`, `[PLACEHOLDER]`, `[ADD_ACTION]` (the Collect/Patch formula to run on add), `[RESET_ACTION]` (e.g. `Reset(inpNewItem)`).

```yaml
- conAddBar:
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
      LayoutGap: =8
      PaddingLeft: =16
      PaddingRight: =12
      DropShadow: =DropShadow.Regular
    Children:
      - [INP_NAME]:
          Control: ModernTextInput
          Properties:
            Placeholder: ="[PLACEHOLDER]"
            FillPortions: =1
            Height: =44
            Width: =Parent.Width
            BasePaletteColor: =varTheme.accent
            Fill: =varTheme.surfaceAlt
            Color: =varTheme.textPrimary
            OnSelect: =Select([BTN_NAME])        # pressing Enter fires the add button
            OnChange: =Set(var[Name]Text, Self.Text)   # optional — for use elsewhere
      - [BTN_NAME]:
          Control: Button
          Properties:
            Layout: ='ButtonCanvas.Layout'.IconOnly
            Icon: ="Add"
            IconStyle: ='ButtonCanvas.IconStyle'.Filled
            Appearance: ='ButtonCanvas.Appearance'.Primary
            BasePaletteColor: =varTheme.accent
            FontColor: =varTheme.onAccent
            Height: =44
            Width: =44
            FillPortions: =0
            DisplayMode: =If(Trim([INP_NAME].Text) = "", DisplayMode.Disabled, DisplayMode.Edit)
            OnSelect: |-
              =[ADD_ACTION];
              [RESET_ACTION]
```

---

### Primary CTA Strip

Prominent action button, right-aligned with fixed width. Do NOT use `FillPortions: =1` — full-width buttons look wrong on tablet-sized canvases and are an anti-pattern outside of mobile phone form factors.

Substitutions: `[BUTTON_TEXT]`, `[ICON_NAME]`, `[ON_SELECT_FORMULA]`.

```yaml
- conCTAStrip:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =RGBA(0,0,0,0)
      FillPortions: =0
      Width: =Parent.Width
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Horizontal
      LayoutAlignItems: =LayoutAlignItems.Center
      LayoutJustifyContent: =LayoutJustifyContent.End    # right-align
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
            FontSize: =15
            FontWeight: =FontWeight.Semibold
            Height: =44
            Width: =200
            FillPortions: =0
            OnSelect: =[ON_SELECT_FORMULA]
```

---

### Quick Actions Strip

Horizontal strip of 3–4 icon+label shortcut buttons inside a card surface. Use on dashboard screens for primary task shortcuts (New, Submit, Review, Export). Each button uses `Layout.IconAbove` and `Appearance.Transparent`. `SpaceEvenly` distributes buttons equally.

⚠️ Use fixed `Width: =80` on each button — do NOT use `FillPortions: =1`. Fixed widths keep buttons compact regardless of how many actions are shown.

Substitutions: `[ACTION_LABEL_N]`, `[ACTION_ICON_N]`, `[ACTION_FORMULA_N]`. Remove the last `btnQuickAction4` block if only 3 actions are needed.

```yaml
- conQuickActions:
    Control: GroupContainer
    Variant: AutoLayout
    Properties:
      Fill: =varTheme.surface
      FillPortions: =0
      Width: =Parent.Width
      Height: =88
      BorderStyle: =BorderStyle.None
      LayoutDirection: =LayoutDirection.Horizontal
      LayoutAlignItems: =LayoutAlignItems.Center
      LayoutJustifyContent: =LayoutJustifyContent.SpaceEvenly
      PaddingLeft: =8
      PaddingRight: =8
      RadiusTopLeft: =12
      RadiusTopRight: =12
      RadiusBottomLeft: =12
      RadiusBottomRight: =12
      DropShadow: =DropShadow.Semilight
    Children:
      - btnQuickAction1:
          Control: Button
          Properties:
            Text: ="[ACTION_LABEL_1]"
            Icon: ="[ACTION_ICON_1]"
            Layout: ='ButtonCanvas.Layout'.IconAbove
            IconStyle: ='ButtonCanvas.IconStyle'.Outline
            Appearance: ='ButtonCanvas.Appearance'.Transparent
            FontColor: =varTheme.textPrimary
            FontSize: =12
            Height: =72
            Width: =80
            FillPortions: =0
            OnSelect: =[ACTION_FORMULA_1]
      - btnQuickAction2:
          Control: Button
          Properties:
            Text: ="[ACTION_LABEL_2]"
            Icon: ="[ACTION_ICON_2]"
            Layout: ='ButtonCanvas.Layout'.IconAbove
            IconStyle: ='ButtonCanvas.IconStyle'.Outline
            Appearance: ='ButtonCanvas.Appearance'.Transparent
            FontColor: =varTheme.textPrimary
            FontSize: =12
            Height: =72
            Width: =80
            FillPortions: =0
            OnSelect: =[ACTION_FORMULA_2]
      - btnQuickAction3:
          Control: Button
          Properties:
            Text: ="[ACTION_LABEL_3]"
            Icon: ="[ACTION_ICON_3]"
            Layout: ='ButtonCanvas.Layout'.IconAbove
            IconStyle: ='ButtonCanvas.IconStyle'.Outline
            Appearance: ='ButtonCanvas.Appearance'.Transparent
            FontColor: =varTheme.textPrimary
            FontSize: =12
            Height: =72
            Width: =80
            FillPortions: =0
            OnSelect: =[ACTION_FORMULA_3]
      - btnQuickAction4:              # remove this block if only 3 actions
          Control: Button
          Properties:
            Text: ="[ACTION_LABEL_4]"
            Icon: ="[ACTION_ICON_4]"
            Layout: ='ButtonCanvas.Layout'.IconAbove
            IconStyle: ='ButtonCanvas.IconStyle'.Outline
            Appearance: ='ButtonCanvas.Appearance'.Transparent
            FontColor: =varTheme.textPrimary
            FontSize: =12
            Height: =72
            Width: =80
            FillPortions: =0
            OnSelect: =[ACTION_FORMULA_4]
```

---

### Section Header

Label for grouping content sections. Use inside scrollable content areas before every content group (stat row, list section, form group).

`Upper()` forces uppercase text — the uppercase + semibold + textSecondary combination creates clear visual anchors without competing with content.

Substitutions: replace the literal string inside `Upper()` with your section title.

```yaml
- txtSectionHeader:
    Control: ModernText
    Properties:
      Text: =Upper("[SECTION_TITLE]")    # produces UPPERCASE — substitute the literal string
      Size: =12
      FontWeight: =FontWeight.Semibold
      Color: =varTheme.textSecondary
      AutoHeight: =true
      PaddingLeft: =16
      PaddingTop: =16
      PaddingBottom: =8
```
