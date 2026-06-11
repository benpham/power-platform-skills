# Screen Templates

Structural skeletons for common Canvas App screen archetypes. Built from
battle-tested reference implementations, with app-specific content stripped
out and replaced with substitution tokens.

## Why this exists

Free-form YAML generation reliably introduces structural bugs (wrong
`FillPortions`, missing `BorderStyle: None`, malformed `LayoutOverflowY`
patterns, etc.) that break visual rendering in subtle ways. Templates
solve this by making the structural skeleton deterministic — the agent
only fills in app-specific values (data sources, field names, labels,
formulas), and never re-writes the layout scaffolding.

## How the screen builder uses these

When the planner assigns a screen to a template archetype:

1. Read the matching template file from `templates/screens/<archetype>.pa.yaml`
2. For every `[TOKEN]` placeholder, substitute the value provided in the
   plan document
3. For repeating blocks (KPI cards, nav buttons, charts), duplicate or
   remove blocks to match the requested count — preserving all structural
   properties (Heights, FillPortions, Padding, Radius, etc.)
4. Write the result to the working directory as `<ScreenName>.pa.yaml`

**Critical rule:** Never modify structural properties when applying the
template. The Heights, Widths, FillPortions, LayoutDirection,
LayoutAlignItems, Padding values, and Radius values in the template have
been validated against the Canvas Apps compiler and runtime. Changing
them is the bug-introducing behavior the template exists to prevent.

## Available archetypes

| Archetype | File | Use when |
|-----------|------|----------|
| Dashboard | `screens/dashboard.pa.yaml` | Overview screen with KPI cards and trend charts |
| List / Filter | `screens/list-filter.pa.yaml` | List of records with search, filters, and a row gallery |
| Detail | `screens/detail.pa.yaml` | Single-record view with metadata facts, primary content, and related items |

(More archetypes may be added — settings, form/edit, tile/grid landing.)

## Theme dependency

All templates reference theme tokens defined in `App.pa.yaml`:
`clrBackground`, `clrSurface`, `clrSurfaceElevated`, `clrTextPrimary`,
`clrTextSecondary`, `clrTextMuted`, `clrAccent`, `clrSuccess`,
`clrWarning`, `clrDanger`, `clrBorderSubtle`, `clrNavActive`. The
planner agent is responsible for emitting an App.pa.yaml that defines
these tokens before any template-based screen is written.

## Token format

Tokens use `[UPPER_SNAKE_CASE]` in square brackets. Tokens never contain
spaces or punctuation. The screen builder must substitute every token
before writing the file — leftover tokens will cause compile errors.

Token categories per template are documented in the header comment of
each template file.
