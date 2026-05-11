# Canvas App Design Guide

This guide helps create distinctive, production-grade Canvas App screens that avoid generic "AI slop" aesthetics.

## Design Thinking Process

Before generating YAML, understand the context and commit to a BOLD aesthetic direction:

- **Purpose**: What problem does this screen solve? Who uses it? What's their context?
- **Tone**: Pick an extreme aesthetic direction - brutally minimal, maximalist information density, retro-futuristic, organic/natural, luxury/refined, playful/toy-like, editorial/magazine, brutalist/raw, art deco/geometric, soft/pastel, industrial/utilitarian, data-dense dashboard, etc.
- **Differentiation**: What makes this UNFORGETTABLE? What's the one thing someone will remember?

**CRITICAL**: Choose a clear conceptual direction and execute it with precision. Bold maximalism and refined minimalism both work - the key is intentionality, not intensity.

## Know Your Control Palette Before Designing

**Run list_controls before committing to any layout.** The available controls are not just technical building blocks — they are design options. Designing without knowing what exists means you'll build inferior versions of things that already exist as polished, semantic components.

Key controls that directly expand your design vocabulary:

| Control | What it enables |
|---------|----------------|
| `ModernCard` | Ready-made card with Title, Subtitle, Description hierarchy, built-in shadow, and `OnSelect` — use this as your card primitive, not `GroupContainer` |
| `Avatar` | User/entity representation with image, initials fallback, and size variants — no need to fake it with a circle and a label |
| `Badge` | Status indicators, counts, and labels with semantic color variants — replaces ad-hoc colored rectangles with text |
| `Progress` | Linear and circular progress display — replaces manual progress bar constructions |
| `ModernTabList` | Tab navigation with selection state built in — replaces button rows with manual highlight logic |

**The pattern to avoid:** Choosing an aesthetic direction, then reaching for `GroupContainer` + `Label` + `Rectangle` to assemble something that already exists. The controls above are not conveniences — they are fundamentally better starting points with richer built-in behavior and visual consistency.

## Know Your Data Sources and APIs Before Creating Collections

**Run list_data_sources and list_apis before creating any local collections with `ClearCollect()` or `Collect()` calls.** The
data sources and APIs you have access to are not just technical details — they are design constraints and opportunities.
Designing without knowing what data you can pull in and how means you'll create static, fake content that doesn't reflect
the real user experience.

## Canvas App Aesthetics Guidelines

### Typography & Text Hierarchy

- **Control Selection**: When there are multiple controls for the same purpose, and one of them is a "Classic" control, favor the modern controls:
	- Favor `ModernText` over `Label`, `ModernCombobox` over `Classic/ComboBox`, `ModernRadio` over `Classic/Radio`, `Button` or `ModernButton` over `Classic/Button`, `ModernTabList` over building tabs with `Button` or `Toggle`, `ModernTextInput` over `Classic/TextInput`, and so on.
- **Font Weight**: Use `ModernText` for headlines with `FontWeight: =FontWeight.Bold` and a large font size. Use `ModernText` with `FontWeight: =FontWeight.Normal` for body content.
- **Size Contrast**: Create dramatic hierarchy with size differences. Headers at 24-32, subheaders at 18-20, body at 14-16.
- **Alignment as Statement**: Mix `Align.Left`, `Align.Center`, `Align.Right` intentionally. Centered text for impact, left-aligned for readability.
- **Font Properties**: Leverage `Size` / `FontSize`, `FontWeight`, `Align`, `VerticalAlign`, and `FontColor` to create visual interest.

### Color & Visual Theme

- **Commit to a Palette**: Use `Color` constants or custom `RGBA()` values consistently throughout.
- **Dominant + Accent**: Choose one dominant color for primary actions and backgrounds, with sharp contrasting accents. Avoid evenly distributed pastels.
- **Contextual Color**: Use `BasePaletteColor` on buttons to reinforce hierarchy.
- **State-Based Color**: Use formulas like `=If(isActive, Color.Blue, Color.Gray)` to create dynamic interfaces.
- **Background Depth**: Don't default to `Color.White`. Use subtle grays, tinted backgrounds, or bold color fills.

### Spatial Composition & Layout

- **Layout Strategy Choice**:
  - Use `ManualLayout` for precise, pixel-perfect designs
  - Use `AutoLayout` for responsive, flexible layouts
- **Asymmetry & Breaking Grid**: Don't center everything. Offset elements. Use unexpected positioning.
- **Spacing as Design**: Generous padding creates breathing room. Dense layouts create energy.
- **Layering**: Use multiple `GroupContainer` controls to create visual depth.
- **Scale Variation**: Mix large and small controls. A massive header with tiny supporting text creates drama.
- **Card UI — use `ModernCard` as the starting point**: For anything that functions as a card, `ModernCard` is the right primitive. `GroupContainer` cannot be clicked and requires workarounds to match what `ModernCard` provides natively — see the Technical Guide for details.

### Cross-Screen Consistency

Structural elements must be **identical** across every screen — not just similar. Inconsistency here destroys the feeling of a coherent app.

- **Nav bars**: Same `Height`, same `PaddingLeft`/`PaddingRight`, same child structure on every screen. Define the nav bar spec once in the plan and copy it exactly.
- **Bottom bars**: Same `Height`, same padding, same button order on every screen. The active item changes; the structure does not.
- **Active nav state**: The bottom nav button for the current screen always uses `varTheme.accent`; all others use `varTheme.textSecondary`. This makes it obvious to the user where they are. Never omit this.
- **Screen transitions**: Use `Fade` for top-level section changes, `Cover`/`UnCover` for forward/back navigation, `None` when tapping the already-active nav item. Pick one pattern and apply it everywhere — mixing transitions randomly makes the app feel broken.
- **Button sizing**: Buttons that appear in the same role (e.g. primary CTA) must have the same `Height` and `FontSize` across screens.
- **Padding rhythm**: Use the spacing scale (4, 8, 16, 24, 32px). Don't mix arbitrary values like 6, 10, 14, 18, 20 — pick from the scale and stay consistent.

### Interactive States & Behavior

- **State-Driven Design**: Use `Set()` variables to create dynamic interfaces that respond to user actions.
- **DisplayMode as Design**: Toggle between `DisplayMode.Edit`, `DisplayMode.View`, and `DisplayMode.Disabled`.
- **Visibility Choreography**: Use `Visible` property with state variables to reveal/hide elements.
- **Button States**: Make buttons feel alive with `BasePaletteColor` changes based on state.
- **Conditional Styling**: Every property can be a formula. Use `If()` statements to change `Fill`, `FontColor`, `Size`.
- **Empty States**: Every gallery or list must have a designed empty state — not blank space. Show an icon, a short message, and ideally a call-to-action. Empty states are a first-run experience and should feel intentional, not forgotten. See TechnicalGuide for the YAML pattern.
- **Text on accent backgrounds**: When a control has an accent-colored `Fill` (selected row, primary button), the text on top must use `varTheme.onAccent`, not `varTheme.textPrimary`. These are different values and mixing them up kills contrast in either light or dark mode.

### Visual Details & Polish

- **DropShadow — use a hierarchy**: Not everything should cast the same shadow. Cards on a background → `Semilight`. Nav bars and sticky headers → `Regular`. Nothing nested inside a card needs a shadow at all. Flat siblings don't need elevation over each other.
- **Border Radius — use a scale**: Small (4–6px) for chips, badges, and tags. Medium (8–12px) for cards and inputs. Large (16–24px) for bottom sheets and modals. Pill (100px) for rounded buttons and avatar containers. Don't mix radii randomly.
- **Transparency**: Use RGBA with alpha < 1 for overlays, subtle backgrounds, and layering.
- **Touch Targets**: Make interactive elements at least 44–48px for mobile. This applies to buttons, gallery rows, and any tappable container.
- **Icons**: Use Fluent icons on buttons and nav items to improve scannability. Every navigation button and primary action button should have an icon. Icon-only buttons must have explicit `Height` and `Width` (minimum 44px). See TechnicalGuide for available icon names and YAML patterns.
- **Data Visualization**: Use appropriate controls with thoughtful `TemplateSize` and spacing.

## Design System Foundation

Web frameworks (React, Angular, Vue) give Power Pages a design system for free — consistent spacing, elevation, color tokens, and component patterns baked into the framework. Canvas Apps has none of that. You must define it explicitly in the plan and apply it everywhere.

### Spacing Scale

Always use multiples of 4px. Never use arbitrary values like 6, 10, 14, 18, 20.

| Token | Value | Typical use |
|-------|-------|-------------|
| xs | 4px | Icon gaps, tight label-to-value spacing |
| sm | 8px | Between closely related elements |
| md | 16px | Standard section padding, card internal padding |
| lg | 24px | Between sections |
| xl | 32–48px | Hero spacing, large visual breaks |

### Elevation Scale

Match shadow weight to visual layer. Don't use the same shadow on everything.

| Level | Value | Use |
|-------|-------|-----|
| 0 | No shadow | Flat elements on the same surface (rows, labels) |
| 1 | `DropShadow.Semilight` | Cards resting on a background |
| 2 | `DropShadow.Regular` | Nav bars, bottom bars, sticky headers |
| 3 | `DropShadow.Heavy` | Modals, bottom sheets, critical overlays |

### Semantic Color Tokens

The minimum `varTheme` record (background, surface, text, accent) is not enough. Every app must define the full token set to handle states, borders, and contrast correctly. Tokens required beyond the minimum:

- `surfaceAlt` — nested cards, alternate gallery rows
- `onAccent` — text and icons placed ON accent-colored backgrounds
- `border` — subtle dividers and card outlines (`RGBA(0,0,0,0.08)` light / `RGBA(255,255,255,0.08)` dark)
- `success`, `error`, `warning` — status badges, validation, alerts

See TechnicalGuide for the full expanded `varTheme` YAML.

### Border Radius Scale

Pick from this scale and apply it consistently. Don't mix radii without reason.

| Scale | Value | Use |
|-------|-------|-----|
| sm | 4–6px | Chips, badges, tags |
| md | 8–12px | Cards, inputs, gallery rows |
| lg | 16–24px | Modal panels, hero cards, bottom sheets |
| pill | 100px | Fully rounded buttons, avatar containers |

## Professional Polish Patterns

These patterns are the difference between an app that works and an app that looks designed. Each addresses a specific quality gap visible when comparing generated apps to professional reference designs.

### 1. Typography Hierarchy — Three Distinct Sizes

Use exactly three text size levels on any screen, each with a clear purpose:

| Level | Size | Weight | Use |
|-------|------|--------|-----|
| Stat / hero value | 28–32 | Bold | Large metrics, totals, counts |
| Body / primary | 14–16 | Semibold (label) or Normal (value) | Row titles, card content, form labels |
| Secondary / micro | 11–13 | Normal or Semibold | Subtitles, timestamps, section headers |

Avoid all-14px screens with no size variation — the hierarchy disappears. Section header labels always use `Size: =12` + `Upper()` + `FontWeight.Semibold`.

### 2. Color Restraint — Accent on Three Things Only

The accent color appears on at most three categories per screen:

1. The active nav item (bottom tab bar)
2. Primary action buttons (`Appearance.Primary`)
3. Stat values in dashboard cards (`Color: =varTheme.accent`)

Everything else uses `textPrimary` or `textSecondary`. Quick action strip icons, secondary buttons, and info labels use `textSecondary` — not accent. Overuse destroys the accent's signal that "this is tappable and important."

### 3. Status as Colored Uppercase Text

For status fields (Approved, Rejected, Pending, Submitted), use a small `ModernText` with `Upper()` and conditional color — not a `Badge` component. This produces cleaner, denser rows:

```yaml
- txtRowStatus:
    Control: ModernText
    Properties:
      Text: =Upper(ThisItem.Status)
      Size: =11
      FontWeight: =FontWeight.Semibold
      Color: |-
        =Switch(
          ThisItem.Status,
          "Approved", varTheme.success,
          "Submitted", varTheme.accent,
          "Rejected", varTheme.error,
          "Pending", varTheme.warning,
          varTheme.textSecondary
        )
      AutoHeight: =false
      Height: =16
      FillPortions: =0
```

### 4. Multi-Column Row Proportioning

Data rows (expense reports, invoices, tasks) should proportion columns with `FillPortions`, not equal widths. A typical 3-column ratio: primary info 3 parts, secondary info 2 parts, status 1 part (50/33/17%). See ComponentLibrary for the Gallery Row — Multi-Column pattern.

### 5. Per-Row Action Button

For rows that need a "View" or "Open" action, use a small fixed-width secondary button on the right side — not a full-row `OnSelect`:

- `Width: =88` — never wider, never `FillPortions: =1`
- `Appearance: Secondary` — does not compete with row content
- `Height: =32` — smaller than standard, fits inside a 56px row

### 6. Quick Actions Strip

A horizontal strip of 3–4 icon+label shortcut buttons inside a card surface. Each button uses `Layout.IconAbove` and `Appearance.Transparent`, distributed with `LayoutJustifyContent: SpaceEvenly`. Use on dashboard screens for primary shortcuts (New, Submit, Review, Export). See ComponentLibrary for the component YAML.

### 7. Card Padding Consistency

Every card uses exactly `16px` padding on all four sides. Never mix padding values (8px top, 16px side, etc.) — inconsistent padding is immediately visible and makes the layout look unfinished. The `LayoutGap` inside the card handles spacing between the value and label.

### 8. Section Headers Organizing Content

Every content group (stat cards, list section, form group) is preceded by a section header:

```yaml
- txtSectionHeader:
    Control: ModernText
    Properties:
      Text: =Upper("Section Title")
      Size: =12
      FontWeight: =FontWeight.Semibold
      Color: =varTheme.textSecondary
      AutoHeight: =true
      PaddingLeft: =16
      PaddingTop: =16
      PaddingBottom: =8
```

The uppercase + semibold + textSecondary combination creates clear visual anchors without competing with content. Full-size text for section headers competes with body text and destroys the hierarchy.

## NEVER Use Generic Canvas App Aesthetics

Avoid these antipatterns:

**Generic Color Choices:**
- ❌ Default white backgrounds (`Color.White`) with no variation
- ❌ Overused blue accent colors without considering context
- ❌ Purple-on-white schemes that scream "generic business app"
- ❌ Timid pastels that lack visual impact

**Predictable Layouts:**
- ❌ Everything centered and evenly spaced with no hierarchy
- ❌ Uniform button sizes and spacing (everything at 40px height, 10px gaps)
- ❌ Forms that look like database entry screens
- ❌ Screens that are just vertical lists of identically-styled buttons

**Lazy Control Choices:**
- ❌ Using `Button` for everything when other controls are better
- ❌ Defaulting to `Classic` controls without considering alternatives
- ❌ Not exploring specialized controls
- ❌ Generic control names like `Button1`, `Label2`
- ❌ Building `Avatar`, `Badge`, `Progress`, `ModernTabList`, or card layouts from primitives when the semantic controls exist — always run list_controls first

**Timid Typography:**
- ❌ All text at size 12-14 with no hierarchy
- ❌ Not using `FontWeight.Bold` or `FontWeight.Semibold` for emphasis
- ❌ Everything left-aligned or everything centered with no variation
- ❌ Ignoring the power of scale contrast

**Missing Interactivity:**
- ❌ Static screens with no state management or visual feedback
- ❌ Buttons that don't change appearance when clicked or disabled
- ❌ No use of `DisplayMode` to guide user flows
- ❌ Forgetting to use `Visible` property for progressive disclosure

**No Attention to Detail:**
- ❌ Ignoring spacing and letting everything be equidistant
- ❌ Not using `DropShadow` or radius properties for visual depth
- ❌ Forgetting to use `RGBA()` for transparency effects
- ❌ Uniform sizes across all controls
- ❌ Buttons without explicit `Height` — they render at default size which clips text or icons
- ❌ Nav bars with different padding or structure across screens — elements shift position as users navigate
- ❌ Content sections without `FillPortions: =1` in a mobile shell layout — content piles up at the top with empty space before the footer
- ❌ Galleries with no empty state — blank space looks broken, not intentional
- ❌ No active state on bottom nav — users can't tell what screen they're on
- ❌ Navigation buttons without icons — text-only nav bars look unfinished
- ❌ Using `varTheme.textPrimary` for text on accent-colored backgrounds — use `varTheme.onAccent`
- ❌ Inconsistent screen transitions — mixing Fade, Cover, and None randomly feels glitchy
- ❌ Arbitrary spacing values (6, 10, 14, 18px) — use the 4px spacing scale
- ❌ Same `DropShadow` level on everything — flat siblings and nested elements don't need elevation over each other
- ❌ A minimal `varTheme` without `onAccent`, `border`, and semantic state colors — these come up constantly and hardcoding them instead leads to inconsistency
- ❌ Missing `BorderStyle: =BorderStyle.None` on nav bars and containers — GroupContainers have a visible border by default; always explicitly set None on any container that should be borderless
- ❌ Hardcoded colors (`Color.White`, `RGBA(255,255,255,1)`, etc.) on any control — all colors must use `varTheme` tokens so dark mode works correctly
- ❌ Invalid icon names (e.g. `Dashboard`, `Board`, `WeatherMoon`) — these render as placeholder circles; only use confirmed icon names from the TechnicalGuide icon list
- ❌ `LayoutAlignItems: Stretch` on a horizontal filter/toolbar row — child wrappers ignore their explicit Height and expand; use `LayoutAlignItems: Center` and an explicit Height on the row instead
- ❌ `Badge` components for simple status text in gallery rows — use a `ModernText` with `Upper()` and a `Switch()` color formula; it reads cleaner and fits tighter rows
- ❌ Accent color on decorative or non-interactive elements (icons in quick-action strips, info labels, dividers) — accent signals "tap here"; spreading it to decorative elements destroys that signal
- ❌ Gallery rows where all columns have equal visual weight — use `FillPortions` proportioning (e.g. 3:2:1) so the primary info column gets more horizontal space than secondary columns
- ❌ Per-row action buttons with `FillPortions: =1` or wider than 100px — they compete with the row content; use fixed `Width: =88` and `Appearance.Secondary`
- ❌ Section header text in mixed case or at body font size — always use `=Upper("...")` formula + `Size: =12` + `FontWeight.Semibold` + `Color: varTheme.textSecondary`
- ❌ Welcome/greeting section with `FillPortions: =1` — this is a fatal layout bug: the hero section expands to fill the entire screen and pushes all stat cards, galleries, and content below the visible area; use `FillPortions: =0` + `Height: =112`
- ❌ `Overflow: =Overflow.Hidden` on content text — this property is only valid on nav title labels where truncation is intentional; on any other text it silently clips the label with "..."; use `AutoHeight: =true` on body and greeting text
- ❌ `DropShadow` on content sections (welcome areas, stat rows, inner card rows) — shadows belong only on floating sticky elements (nav bars, footer bars, popup cards); multiple DropShadow layers in the same view create overlapping lines that make the layout look broken

## Creative Interpretation

Interpret creatively and make unexpected choices:

- **Vary Themes**: Don't always use light backgrounds. Try dark themes, colored backgrounds, or bold fills.
- **Mix Layout Strategies**: Combine `ManualLayout` precision with `AutoLayout` flexibility.
- **Experiment with Control Types**: Explore beyond basic buttons and labels.
- **Context-Specific Palettes**: A game uses playful colors. A dashboard uses data-viz colors. A form uses sophisticated grays.
- **No Design Should Be the Same**: Each screen should feel custom-designed for its purpose, not templated.

**IMPORTANT**: Match implementation complexity to the aesthetic vision:

- **Maximalist designs** need elaborate control hierarchies, dynamic state management, conditional visibility, layered containers, and rich color palettes.
- **Minimalist designs** need restraint, precision spacing, careful typography choices, subtle color usage, and attention to negative space.
- **Elegance comes from executing the vision well**, whether controlled chaos or refined simplicity.

## Design Process Summary

1. **Discover your palette** — Run list_controls before committing to any design direction
2. **Choose an aesthetic direction** — Commit to a specific, bold tone (see Design Thinking Process above)
3. **Plan visual hierarchy** — What are the primary, secondary, and tertiary elements? How do they relate?
4. **Choose layout strategy** — ManualLayout for precision; AutoLayout for responsiveness
5. **Plan interactivity** — What state variables drive dynamic behavior? What does the user experience over time?
6. **Implement YAML** — Execute the vision with intentional aesthetic choices at every property
7. **Validate** — Use compile_canvas early, not just at the end
8. **Refine** — Polish spacing, color, sizing, and depth until the design feels intentional

Remember: Canvas Apps can be visually striking and memorable despite platform constraints. Don't hold back. Show what can truly be created when thinking outside the box and committing fully to a distinctive vision.