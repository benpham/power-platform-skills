# Canvas App Plan — Document Templates

These templates define the structure for `canvas-app-plan.md`, the single source of truth
consumed by `canvas-screen-builder` agents. Use the mode-appropriate template below.

---

## CREATE Mode Plan Structure

```markdown
# Canvas App Plan

## Mode
CREATE

## App Requirements
[The original user requirements passed to this agent]

## Working Directory
[The absolute path where .pa.yaml files should be written]

## Discovery Summary
- Controls available: [N] — notable: [list of most relevant]
- Data sources: [names or "none connected"]
- Connectors: [names or "none connected"]

## Data Source Schemas
[For each data source used in the app, embed the FULL output of get_data_source_schema]
[Screen builders will reference column names and Power Fx types from here]
[Omit entirely if no data sources are used]

### [DataSourceName]
[Full get_data_source_schema output]

## API Details
[For each connector used in the app, embed the FULL output of describe_api]
[Screen builders will reference operation names and parameters from here]
[Omit entirely if no connectors are used]

### [ApiName]
[Full describe_api output]

## Screens
| Screen | File | Purpose | Key Controls |
|--------|------|---------|--------------|
| [Name] | [Name].pa.yaml | [description] | [controls] |

## Aesthetic Direction
- Palette: [description]
- Primary background: RGBA([...])
- Accent color: RGBA([...])
- Text primary: RGBA([...])
- Text secondary: RGBA([...])
- Layout strategy: [AutoLayout (Vertical/Horizontal) / ManualLayout + rationale]
- Typography scale: [header size/weight, body size/weight, caption size]

## Named Variables and Shared State
[App-level variables, named formulas, collection names — so each builder uses consistent names]
[Example: selectedItem (Record), isLoading (Boolean), appTheme (Record with color fields)]

## Control Definitions
[For each control type used in the design, embed the FULL output of describe_control]
[Builders will reference property names from here — do not summarize or abbreviate]

### [ControlTypeName]
[Full describe_control output]

### [ControlTypeName]
[Full describe_control output]

## Per-Screen Specifications

Each screen is either built from a **template archetype** (preferred when one
fits cleanly) or in **freeform** mode (full from-scratch generation). Pick
the template option whenever the screen fits — it produces structurally
reliable output and saves the screen-builder agent from re-deriving layout
properties from scratch.

### Choosing an archetype

| Archetype | When to use |
|-----------|-------------|
| `dashboard` | Overview screen with 2-4 KPI cards and 1-3 trend charts |
| `list-filter` | List of records with search, dropdown filters, and a row gallery |
| `detail` | Single-record detail view with metadata fact row, content card, and related items |
| `freeform` | None of the above is a clean fit. Builder writes YAML from scratch using the spec below. |

If a screen could plausibly fit a template but the user wants something the
template doesn't support, prefer `freeform` over forcing a bad fit.

### Templated screen specification

When `Archetype` is anything except `freeform`, provide a `Substitutions` block
with **every token** the chosen template requires. Tokens for each archetype
are listed in the header comment of the corresponding template file at
`${CLAUDE_PLUGIN_ROOT}/templates/screens/<archetype>.pa.yaml`.

```markdown
### [Screen Name]
- **File:** [Name].pa.yaml
- **Purpose:** [description]
- **Archetype:** dashboard

#### Substitutions
| Token | Value |
|-------|-------|
| SCREEN_NAME | [Name] |
| SCREEN_PREFIX | [2-3 char prefix, unique across the app] |
| APP_BRAND | [text shown top-left in header] |
| NAV_1_LABEL | [Tab label] |
| NAV_1_TARGET | [Screen name to navigate to] |
| NAV_1_ACTIVE | [true if this is the active tab, false otherwise] |
| ... | ... |

#### Block counts
- KPI cards: [2-4, defaults to 3]
- Charts: [1-3, defaults to 3]
- Nav buttons: [1-N, defaults to 4]

(Block counts only apply to archetypes with repeating blocks. If the requested
count differs from the template's canonical count, the screen-builder removes
or duplicates blocks to match.)
```

### Freeform screen specification

```markdown
### [Screen Name]
- **File:** [Name].pa.yaml
- **Purpose:** [description]
- **Archetype:** freeform
- **Layout:** [VerticalAutoLayout / ManualLayout, root container details]
- **Key Controls:** [list with purpose of each]
- **Data Binding:** [variable names, data source references, collection names]
- **Navigation:** [which screen(s) this navigates to, trigger conditions]
- **State:** [any local variables set in OnVisible]
```

## TechnicalGuide Key Conventions
[Embed the most critical YAML syntax rules from TechnicalGuide.md that screen-builders must follow:
- Formula prefix (= required)
- Multi-line formula syntax (|- block scalar)
- String quoting rules
- Record literal syntax
- Enum escaping patterns
- Any patterns specific to this app's control choices]
```

---

## EDIT Mode Plan Structure

```markdown
# Canvas App Plan

## Mode
EDIT

## Edit Requirements
[The original user edit requirements passed to this agent]

## Working Directory
[The absolute path where .pa.yaml files are located]

## Current App Summary
- Screens: [list each screen with brief description]
- Layout strategy: [ManualLayout / AutoLayout / mixed]
- Current palette:
  - Background: RGBA([...])
  - Accent: RGBA([...])
  - Text primary: RGBA([...])
  - Text secondary: RGBA([...])
- Variables in use: [list variable names and types]
- Data sources: [names or "none connected"]

## Screens to Modify
| Screen | File | Summary of Changes |
|--------|------|--------------------|
| [Name] | [Name].pa.yaml | [description] |

## Screens to Add
| Screen | File | Purpose |
|--------|------|---------|
| [Name] | [Name].pa.yaml | [description] |
(omit this section if no new screens)

## Data Source Schemas
[For each data source involved in the edit, embed the FULL output of get_data_source_schema]
[Editors will reference column names and Power Fx types from here]
[Omit entirely if no data sources are involved]

### [DataSourceName]
[Full get_data_source_schema output]

## API Details
[For each connector involved in the edit, embed the FULL output of describe_api]
[Editors will reference operation names and parameters from here]
[Omit entirely if no connectors are involved]

### [ApiName]
[Full describe_api output]

## Control Definitions
[For each NEW control type not already in the existing app, embed the FULL output of describe_control]
[Editors will reference property names from here — do not summarize or abbreviate]
[Omit entirely if no new control types are being added]

### [ControlTypeName]
[Full describe_control output]

## Per-Screen Edit Specifications

### [Screen Name] (Existing)
- **File:** [Name].pa.yaml
- **Current State:** [brief summary of what the screen currently contains]
- **Changes Required:** [specific numbered list of changes to apply]
- **Controls to Add:** [control name, type, properties — or "none"]
- **Controls to Remove:** [control name — or "none"]
- **Properties to Update:** [control name → property name → new value]

### [Screen Name] (New)
- **File:** [Name].pa.yaml
- **Purpose:** [description]
- **Layout:** [VerticalAutoLayout / ManualLayout, root container details]
- **Key Controls:** [list with purpose of each]
- **Data Binding:** [variable names, data source references, collection names]
- **Navigation:** [which screen(s) this navigates to, trigger conditions]
- **State:** [any local variables set in OnVisible]

## TechnicalGuide Key Conventions
[Embed the most critical YAML syntax rules from TechnicalGuide.md that screen-editors must follow:
- Formula prefix (= required)
- Multi-line formula syntax (|- block scalar)
- String quoting rules
- Record literal syntax
- Enum escaping patterns
- Any patterns specific to controls used in this edit]
```
