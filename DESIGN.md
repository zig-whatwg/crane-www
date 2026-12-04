---
name: Crane
description: The browser, minus the pixels - Crane's front door, drawn as an exploded service-manual view of a headless web engine.
colors:
  paper: "#f7f8f9"
  paper-2: "#eceef1"
  ink: "#1a1b1e"
  ink-2: "#55585e"
  rule: "#d3d7dc"
  rule-strong: "#a6acb4"
  blue: "#0b57a8"
  blue-ink: "#0a4a8f"
  blue-wash: "#e1e9f3"
  select: "#cfe0f5"
  absent: "#878c93"
  pass: "#2e7d32"
  fail: "#b3261e"
  block: "#5b6168"
  face-left: "#e0e4e9"
  face-right: "#eef0f3"
  code-bg: "#eef0f3"
  proto: "oklch(0.55 0.18 320)"
  proto-tint: "oklch(0.93 0.045 320)"
  proto-mid: "oklch(0.85 0.085 320)"
  proto-shade: "oklch(0.76 0.12 320)"
  proto-on: "#ffffff"
  run: "oklch(0.80 0.15 80)"
  run-tint: "oklch(0.96 0.05 88)"
  run-mid: "oklch(0.90 0.10 84)"
  run-shade: "oklch(0.83 0.13 80)"
  run-on: "#1a1b1e"
  net: "oklch(0.66 0.11 195)"
  net-tint: "oklch(0.94 0.035 195)"
  net-mid: "oklch(0.87 0.065 195)"
  net-shade: "oklch(0.78 0.09 195)"
  net-on: "#1a1b1e"
  doc: "oklch(0.50 0.15 255)"
  doc-tint: "oklch(0.93 0.035 255)"
  doc-mid: "oklch(0.85 0.07 255)"
  doc-shade: "oklch(0.75 0.10 255)"
  doc-on: "#ffffff"
  eng: "oklch(0.34 0.035 262)"
  eng-tint: "oklch(0.46 0.04 262)"
  eng-mid: "oklch(0.37 0.035 262)"
  eng-shade: "oklch(0.31 0.03 262)"
  eng-on: "#ffffff"
  film: "oklch(0.95 0.022 245)"
  field: "oklch(0.36 0.10 255)"
  on-field: "#f5f7fa"
  on-field-2: "oklch(0.86 0.035 250)"
  field-rule: "oklch(0.50 0.08 255)"
  field-pass: "oklch(0.87 0.14 150)"
  field-link: "oklch(0.88 0.07 230)"
  title: "#1a1b1e"
  on-title: "#eef0f3"
  on-title-2: "#a9aeb5"
  title-rule: "#3a3d43"
  title-link: "oklch(0.85 0.07 240)"
typography:
  display:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(2.7rem, 1.2rem + 3.4vw, 4.5rem)"
    fontWeight: 760
    lineHeight: 0.95
    letterSpacing: "-0.03em"
    fontVariation: "'wdth' 112"
  headline:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(1.6rem, 1.2rem + 1.2vw, 2.3rem)"
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: "-0.02em"
    fontVariation: "'wdth' 108"
  figure:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(1.7rem, 1.2rem + 1.5vw, 2.6rem)"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "-0.02em"
    fontFeature: "'tnum' 1, 'lnum' 1"
    fontVariation: "'wdth' 96"
  title:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "1.1rem"
    fontWeight: 700
    lineHeight: 1.3
  brand:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "1.05rem"
    fontWeight: 800
    letterSpacing: "0.08em"
    fontVariation: "'wdth' 118"
  lede:
    fontFamily: "Source Serif 4, Iowan Old Style, Georgia, serif"
    fontSize: "clamp(1.08rem, 1rem + 0.2vw, 1.2rem)"
    fontWeight: 400
    lineHeight: 1.5
  body:
    fontFamily: "Source Serif 4, Iowan Old Style, Georgia, serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.6
  ui:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "0.95rem"
    fontWeight: 650
  label:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "0.78rem"
    fontWeight: 650
    letterSpacing: "0.06em"
    fontVariation: "'wdth' 78"
  callout:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "19px"
    fontWeight: 650
    letterSpacing: "0.05em"
    fontVariation: "'wdth' 80"
  code:
    fontFamily: "Source Code Pro, ui-monospace, SF Mono, Menlo, monospace"
    fontSize: "0.86rem"
    fontWeight: 400
    lineHeight: 1.55
    fontFeature: "'liga' 0, 'calt' 0"
rounded:
  none: "0px"
  hairline: "2px"
  balloon: "50%"
spacing:
  gutter: "clamp(1rem, 3.2vw, 3rem)"
  header: "3.5rem"
  header-phone: "3.25rem"
  measure: "64ch"
  section: "clamp(3rem, 8vh, 5.5rem)"
  panel: "1rem"
  cell: "1.1rem 1.25rem 1.15rem 0"
  step: "3rem"
components:
  nav-link:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.ui}"
    padding: "0 1.25rem"
    height: "{spacing.header}"
  nav-link-hover:
    backgroundColor: "{colors.paper-2}"
  nav-link-current:
    textColor: "{colors.blue}"
  tab:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.ui}"
    rounded: "{rounded.none}"
    padding: "0.7rem 0.6rem"
  tab-hover:
    backgroundColor: "{colors.paper-2}"
  tab-selected:
    backgroundColor: "{colors.doc}"
    textColor: "{colors.doc-on}"
  target-pressed:
    backgroundColor: "{colors.doc}"
    textColor: "{colors.doc-on}"
    typography: "{typography.code}"
    padding: "0.5rem 0.8rem"
  command-block:
    backgroundColor: "{colors.code-bg}"
    textColor: "{colors.ink}"
    typography: "{typography.code}"
    rounded: "{rounded.hairline}"
    padding: "0.7rem 0.85rem"
  button-copy:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.hairline}"
    padding: "0.25rem 0.45rem"
  button-copy-done:
    textColor: "{colors.doc}"
  panel:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "{spacing.panel}"
  balloon-part:
    backgroundColor: "{colors.proto}"
    textColor: "{colors.proto-on}"
    rounded: "{rounded.balloon}"
    size: "2.1rem"
  balloon-absent:
    backgroundColor: "{colors.film}"
    textColor: "{colors.ink-2}"
    rounded: "{rounded.balloon}"
    size: "2.1rem"
  balloon-step:
    backgroundColor: "{colors.doc}"
    textColor: "{colors.doc-on}"
    rounded: "{rounded.balloon}"
    size: "3rem"
  part-row-active:
    backgroundColor: "{colors.proto-tint}"
    textColor: "{colors.ink}"
  detail-tag:
    backgroundColor: "{colors.doc}"
    textColor: "{colors.doc-on}"
    typography: "{typography.label}"
    padding: "0.65rem 1rem"
  detail-step-active:
    backgroundColor: "{colors.doc-tint}"
  field-section:
    backgroundColor: "{colors.field}"
    textColor: "{colors.on-field}"
    padding: "{spacing.section}"
  schedule-figure-pass:
    textColor: "{colors.field-pass}"
    typography: "{typography.figure}"
  titleblock:
    backgroundColor: "{colors.title}"
    textColor: "{colors.on-title}"
    padding: "0.8rem 1rem 1rem"
  note:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "0.9rem 1.1rem"
---

# Design System: Crane

## Overview

**Creative North Star: "The Service Manual Sheet"**

Crane is drawn the way an engine is documented in a service manual. The site is a set of drawing sheets (Sheet 1 of 2, the general arrangement; Sheet 2 of 2, the assembly instructions), and every surface is a part a draughtsman would recognise: an exploded axonometric of the engine, numbered callout balloons on leader lines, a parts list keyed to them, a detail-view frame, schedule tables with hairlines, and a title block for a footer. The top plate of the drawing, Pixels, is an empty dashed outline: "minus the pixels" made literal, and the reason dashed grey means absence everywhere in the system.

The ground is cool drafting white, the same paper as Crane's results site, so a visitor crossing between the two feels one project. Linework is black ink at 1 to 1.5px. Colour is a key, not a decoration: each engine subsystem keeps one hue across its plates, balloons and key, and four grounds (paper, a pale blue film behind drawings, a deep spec-blue field under the measurements, and an ink title block) do the large-scale colour work. Green and red are held back for pass and fail. Type is Archivo on its width axis (expanded for display, condensed for lettering), with Source Serif 4 for reading and Source Code Pro for commands.

The density is a working drawing's: generous margins around tight, ruled tables. Motion is one authored event, the assembly coming apart on arrival, plus a plate lifting along its leader line when its part is pointed at. The mark (three stacked isometric plates, the top one dashed) is a **proposal awaiting the user's approval**; PRODUCT.md forbids treating any mark as settled until then.

**Key Characteristics:**
- Exploded axonometric of nine plates, numbered 1 to 9, the top plate dashed and empty.
- Colour-keyed assembly: protocols magenta-violet, runtime amber, network and storage teal, document blue, engine slate.
- Hairline-ruled, square-cornered parts: tables, frames and title blocks instead of cards.
- Archivo's width axis carries the voice: expanded headings, condensed caps lettering.
- No shadows, no gradients; depth is drawn, not lit.
- Dashed grey always means "not here" (not in 0.1, not yet).

## Colors

A cool drafting white sheet in black ink, keyed by five subsystem hues and grounded by four fields, with the results site's pass, fail and blocking colours reserved for results.

### Primary
- **Spec Link Blue** (`blue`): the results site's link blue. Links, the focus outline (2px, 3px offset), the current page in the masthead, the active state of the Pixels plate, and comment colour (`blue-ink`) in code. `blue-wash` and `select` are its pale washes for the fallback active row and text selection.
- **Document Blue** (`doc`): the document subsystem's hue, and also the system's selected and confirmed state: the selected path tab, the pressed release target, a copied command's confirmation, the Detail A head and frame, and the Get started step balloons. Its `doc-tint` lights the spec step being read.

### Secondary: the subsystem key
Each family carries a base (balloon fill and key dot), `-tint` (plate top), `-mid` (plate right face, and the active plate's top), `-shade` (plate left face, under the hatching) and `-on` (numeral on the balloon). A part opts in with its subsystem class, which maps the family onto local `--c`, `--c-tint`, `--c-mid`, `--c-shade`, `--c-on`.
- **Protocol Violet** (`proto` family): part 2, CDP and MCP.
- **Runtime Amber** (`run` family): parts 3 and 4, the accessibility tree and the event loop. Takes ink numerals.
- **Network Teal** (`net` family): parts 5 and 6, networking, workers and storage. Takes ink numerals.
- **Document Blue** (`doc` family): parts 7 and 8, CSS, DOM and HTML.
- **Engine Slate** (`eng` family): part 9, V8, the dark base plate. Its ramp is inverted (tint lighter than base) because the plate is drawn dark; its hatching is drawn in paper rather than ink.

### Tertiary: the fields
- **Drawing Film** (`film`): a pale blue film behind the exploded view, the "Not in 0.1" band and the Get started sheet index.
- **Measurement Field** (`field`): the deep spec-blue ground of the measurement schedule. The section re-binds ink, ink-2, rule, pass, link and code-bg to `on-field`, `on-field-2`, `field-rule`, `field-pass`, `field-link` and a 20% darker mix of the field, so every component inside works unchanged.
- **Title Ink** (`title`): the footer title block, with `on-title`, `on-title-2`, `title-rule` and `title-link` re-bound the same way.

### Neutral
- **Drafting White** (`paper`): the page and every reading surface. `paper-2` is the hover fill for tabs, nav links and targets.
- **Drawing Ink** (`ink`): text, all linework, the masthead and section rules. `ink-2` for secondary text, captions and labels.
- **Hairline** (`rule`, `rule-strong`): table rows, column dividers, the copy button's border, the dashed note frame.
- **Absence Grey** (`absent`): dashed outlines of what is not there: the Pixels plate, its balloon and key dot, the band drawing.
- **Plate Faces** (`face-left`, `face-right`): the fallback faces of a plate with no subsystem.
- **Command Ground** (`code-bg`): command blocks and the Zig source column.

### Semantic (reserved)
- **Passing Green** (`pass`), **Failure Red** (`fail`), **Blocking Grey** (`block`): the results site's meanings, carried across by brand commitment. Only `pass` renders today (the WPT and framework figures); `fail` and `block` are declared and reserved for the first result that needs them.

### Named Rules
**The Subsystem Key Rule.** A subsystem keeps one hue everywhere it appears (plate, balloon, key dot, active row tint), and no subsystem may be green or red.

**The Pass-Fail Reserve Rule.** Green means passing, red means failure, grey means blocking; none of them is ever used decoratively.

**The Four Grounds Rule.** A section sits on paper, film, the measurement field or the title ink, and nothing else. A coloured ground re-binds the ink tokens rather than restyling its children.

**The Dashed Absence Rule.** A dashed grey outline means "not in this release". It is never a decorative border.

## Typography

**Display Font:** Archivo, variable on weight (100 to 900) and width (62% to 125%), self-hosted (with Helvetica Neue, Arial)
**Body Font:** Source Serif 4, self-hosted, shared with the results site (with Iowan Old Style, Georgia)
**Label/Mono Font:** Source Code Pro (with ui-monospace, SF Mono, Menlo), ligatures and contextual alternates off

**Character:** an engineering grotesque that stretches wide for headings and narrows for lettering, beside a calm reading serif. The pairing reads as a drawing sheet with prose notes, not a spec document and not a dev-tool terminal.

### Hierarchy
- **Display** (760, fluid to 4.5rem, line-height 0.95, width 112%, max 11ch): the home headline only, with "minus the pixels." in ink-2 at 420. The Get started sheet title uses the same voice to 4.4rem. Phones fix it at 2.45rem.
- **Headline** (700, fluid to 2.3rem, line-height 1.05, width 108%): section and parts-list headings, the absence band, Get started step headings (to 2.15rem).
- **Figure** (700, fluid to 2.6rem, width 96%, tabular lining numerals): measurement figures; the denominator drops to 400 in ink-2.
- **Title** (700, 1.1rem, line-height 1.3): part names, bill-of-materials subheads; schedule row heads at 1.05rem.
- **Lede** (Source Serif 4, fluid to 1.2rem, line-height 1.5, 40ch): the hero lede; a second, quieter lede follows in ink-2.
- **Body** (Source Serif 4, 1.0625rem, line-height 1.6, measure 64ch): all prose, captions and the title block's colophon.
- **UI** (Archivo 550 to 650, 0.92 to 0.95rem): navigation, tabs, "more" links, table cells in schedules and bills of materials.
- **Label** (Archivo 650, 0.78rem, width 78%, 0.06em tracking, uppercase, ink-2): the lettering of the drawing: table column heads, figure captions, the sheet number, the Detail A tag, title-block field names.
- **Callout** (Archivo 650, 19px in the drawing's 790-unit viewBox, width 80%, 0.05em, uppercase): plate names in the drawing; plate sub-lines at 18px, 450, width 92%, ink-2; balloon numerals at 18px, 700 (22px on phones, where names hide).

### Named Rules
**The Width Axis Rule.** Width carries hierarchy: expanded (108 to 118%) for display, headlines and the wordmark; condensed (78 to 90%) for labels, callouts and balloon numerals; normal for UI.

**The Serif Reads Rule.** Sentences a person reads are set in Source Serif 4; Archivo is for headings, lettering, controls and tabular data.

**The Tabular Figures Rule.** Every number in a table, balloon or figure uses tabular lining numerals.

## Layout

The recurring grid is a 5:7 split (`minmax(0, 5fr) minmax(0, 7fr)`): the home assembly (text and picker left, drawing right), every section head (heading left, intro right, bottom-aligned), the Detail A spec and source columns, its footer, and the bill of materials. The Get started sheet is a 15rem sheet index on film beside the body.

Page margins are the fluid gutter (1rem to 3rem). Sections pad vertically by `section` and are separated by a full-width 1px ink rule. Prose is held to 64ch; ledes to 40 to 44ch; part descriptions to 52ch.

The masthead is a sticky title-block strip 3.5rem tall (3.25rem on phones), split by vertical ink rules into the wordmark, the sheet number and three nav cells. On desktop the drawing is sticky beside the parts list, filling the viewport below the masthead, so plates lift beside the rows being read.

Breakpoints: at 68rem the assembly collapses to one column (hero, then drawing, then parts), the 5:7 splits stack, the title block goes to two columns and the sheet index becomes a two-column list. At 44rem the drawing leads the page, cropped to 20rem and held half assembled with balloons only (no names, larger numerals), the path tabs go 2 by 2, Detail A stacks spec over source, schedules become stacked rows, the title block goes to one column and the sheet index hides.

## Elevation & Depth

Flat. There are no shadows and no gradients; depth is drawn. The exploded view builds depth from axonometric geometry: each plate is a tinted top face with a `-mid` right face and a `-shade` left face under 45-degree hatching (6px pitch, ink at 40%). The only z-movement is literal: on load the plates start stacked and separate along the vertical axis (1300ms, `cubic-bezier(0.16, 1, 0.3, 1)`, all plates together after 150ms; the callouts then fade in one by one, 420ms each, 55ms apart), and an active plate lifts 14px with heavier linework (2.2px) and its `-mid` top. Reduced motion and phones get the settled drawing with no animation.

`box-shadow` appears twice, and both times as linework, not elevation: the current nav link's 3px inset underline, and the double ring (paper, then ink) around an active part's balloon.

### Named Rules
**The Drawn Depth Rule.** Depth comes from the drawing's geometry and hatching, never from light. If a surface needs to stand forward, rule it or draw it; do not shadow it.

**The One Motion Rule.** The assembly comes apart once, on arrival. Everything else is a state change of at most 360ms.

## Shapes

Square corners and hairlines. Frames, panels, tabs, tables, the detail view and the title block are all square, ruled in ink (1 to 1.5px) or in `rule`. The only rounding is a 2px hairline radius on command blocks, the copy button and the focus outline. Circles are reserved for callout balloons (part balloons 2.1rem, step balloons 3rem, inline balloons 1.35rem). Dashed strokes mean absence (7 5 on plates, 4 3 on balloons, 8 6 in the band drawing); a dashed `rule-strong` frame marks a note.

The proposed mark is three stacked isometric plates, the lower two filled, the top one dashed, scaled to the wordmark in the masthead and title block, and as the favicon with its own light and dark colours. It remains a proposal until the user approves it.

## Components

### Navigation (the masthead)
- **Character:** the top strip of a drawing's title block.
- **Style:** paper ground, 1px ink bottom rule; the wordmark cell (proposed mark plus CRANE at 800, width 118%) is ruled off on the right; nav cells are ruled off on the left in `rule`.
- **States:** hover fills `paper-2`; the current page turns link blue with a 3px inset underline.
- **Mobile:** the sheet number hides; nav cells tighten to 0.55rem padding.

### Path picker (tabs)
- **Character:** the page's primary action, a working tablist set like a drawing's revision table.
- **Shape:** four square cells in a 1px ink frame, divided by ink rules; the selected panel hangs beneath in the same frame.
- **States:** hover `paper-2`; selected fills document blue with white text, its inline balloon turning paper. Arrow keys, Home and End move between tabs. Without script, every panel shows in sequence.

### Command block and copy button
- **Style:** `code-bg` with a 1px `rule` border and 2px radius; commands in Source Code Pro at 0.86rem, comments in ink-2, keywords in `blue-ink`.
- **Copy:** a small uppercase Archivo button in its own column at the block's top right (the command scrolls beside it, never under it), paper with a `rule-strong` border; hover darkens the border to ink; on success it turns document blue, not green, because green means passing. Hidden without script.

### Parts list
- **Character:** the drawing's key, read beside it.
- **Row:** a balloon column (2.4rem) beside name, description and spec/test references, ruled in `rule` below.
- **Balloon:** filled in its subsystem hue with the `-on` numeral; the Pixels balloon is dashed absence grey.
- **Active:** hovering or focusing a row, a plate or a balloon lights the row in its subsystem `-tint` (180ms), rings the balloon in paper and ink, and lifts the matching plate.
- **Key:** a row of subsystem dots, with a dashed dot for "Not in 0.1".

### Exploded view (signature)
Nine plates on a dash-dot centre axis, each a focusable button with a leader line ending in a dot, a balloon, an uppercase callout name and a sub-line. Plates take their subsystem's tint, mid and shade faces under ink linework (1.4px); the Pixels plate is unfilled and dashed in absence grey, and turns link blue when active. Focus-visible thickens the balloon ring to 3.5px. A caption line (Fig. 1, and the dated run it was measured against) sits under a `rule` at the drawing's foot.

### Detail A (spec beside source)
- **Frame:** 1.5px document blue border; the head is a document blue band carrying the detail's label and the source link in white.
- **Body:** spec steps (numbered in document blue, serif text) beside Crane's Zig on `code-bg`, row by row, ruled in `rule`; hovering a step tints both cells `doc-tint`.
- **Foot:** two notes under a 1px ink rule, split 5:7.

### Measurement schedule
- **Ground:** the deep spec-blue field, re-bound so ink, rules, links and pass green read on it.
- **Table:** Archivo rows ruled in hairlines, a 1.5px header rule, row heads at 26% width with serif small print, big tabular figures (passing figures in field green), a "beside it" comparison list and a dated run link. The caption sits below, in serif. On phones each row stacks.
- The same schedule pattern, on paper, lists the four paths ("Start where you are") and the bill of materials.

### Title block (footer)
A five-column grid (2fr, then four 1fr) on title ink: the wordmark and colophon, then Status, Source, Evidence and Sheet fields, each headed by a label and divided by `title-rule`. Two columns at 68rem, one at 44rem.

### Get started steps
Each step opens under a 1.5px ink rule with a 3rem document blue balloon beside its headline (2.5rem on phones, stacked). Sub-steps carry inline balloons in their subsystem hue. The release-target switch is a row of square monospace cells in an ink frame, pressed filling document blue. Notes are dashed `rule-strong` frames with a label title; a warning turns the frame solid ink.

## Do's and Don'ts

### Do:
- **Do** put every new surface on one of the four grounds (paper, film, field, title ink) and re-bind ink tokens for a coloured ground instead of restyling its children.
- **Do** key anything about a subsystem to its hue family (`proto`, `run`, `net`, `doc`, `eng`) across plate, balloon, key and active tint.
- **Do** draw absence as a dashed absence-grey outline, and say in words what is absent.
- **Do** build structure from ink and hairline rules, square corners and ruled tables: schedules, frames and title blocks.
- **Do** set reading text in Source Serif 4 at 64ch and lettering in condensed Archivo caps at 0.78rem.
- **Do** keep every figure in tabular lining numerals, with its run and date beside it.
- **Do** keep the mark flagged as a proposal until the user approves it.

### Don't:
- **Don't** use shadows, gradients or rounded cards; depth is drawn, and corners are square except the 2px hairline radius and the circular balloons.
- **Don't** use green, red or blocking grey for anything but pass, failure and blocking, and never give a subsystem a green or red hue.
- **Don't** use a dashed outline as decoration; dashed means not here.
- **Don't** add motion beyond the single assembly-to-exploded settle and sub-400ms state changes; reduced motion gets the settled drawing.
- **Don't** reach for the category's split hero with a terminal card, a three-up feature grid, dark neon or terminal costume.
