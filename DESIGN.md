---
name: Crane
description: The browser, minus the pixels - Crane's front door, drawn as an exploded service-manual view of a headless web engine, on a framed drawing sheet.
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
  title: "#1a1b1e"
  on-title: "#eef0f3"
  on-title-2: "#a9aeb5"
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
  section:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(2.2rem, 1.1rem + 2.9vw, 4.1rem)"
    fontWeight: 760
    lineHeight: 0.98
    letterSpacing: "-0.03em"
    fontVariation: "'wdth' 112"
  peak:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(3.2rem, 1rem + 7.4vw, 8.6rem)"
    fontWeight: 770
    lineHeight: 0.9
    letterSpacing: "-0.04em"
    fontFeature: "'tnum' 1, 'lnum' 1"
    fontVariation: "'wdth' 104"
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
  rail: "1.75rem"
  zones-h: "1.6rem"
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
    backgroundColor: "{colors.paper}"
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
    backgroundColor: "{colors.paper-2}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    padding: "0.65rem 1rem"
  detail-step-active:
    backgroundColor: "{colors.doc-tint}"
  schedule-figure-pass:
    textColor: "{colors.pass}"
    typography: "{typography.figure}"
  zone-strip:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink-2}"
    typography: "{typography.label}"
    height: "{spacing.zones-h}"
  zone-letter:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    width: "{spacing.rail}"
  peak-figure:
    textColor: "{colors.pass}"
    typography: "{typography.peak}"
  revisions:
    textColor: "{colors.on-title}"
    padding: "0.6rem 1rem 1rem"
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

Crane is drawn the way an engine is documented in a service manual, and the site is the drawing sheet itself. It is two sheets (Sheet 1 of 2, the general arrangement; Sheet 2 of 2, the assembly instructions), each inside a ruled frame: ink side rails carrying zone letters (A to F, one per section, on both rails) and a numbered column strip, 1 to 8, along the top and the bottom edge. Inside the frame every surface is a part a draughtsman would recognise: an exploded axonometric of the engine with the parts' own geometry drawn on each plate, numbered callout balloons on leader lines, a Detail A ring pointing to the spec-beside-source view, a parts list keyed to the balloons, schedule tables with hairlines, dimensioned figures, and a title block with a revision table for a footer. The top plate, Pixels, is an empty dashed outline: "minus the pixels" made literal, and the reason dashed grey means absence everywhere in the system. It returns in "Not in 0.1" as a dashed plate dimensioned clientX 0 and clientY 0.

The ground is cool drafting white, the same paper as Crane's results site, so a visitor crossing between the two feels one project. Linework is black ink at 1 to 1.5px. Colour is a key, not a decoration, and it is restrained (the user, 2026-12-03: "too much color, I just didn't want to go monochromatic"): plates rest as ink on paper and take their subsystem hue only while lifted; colour lives in the balloons, the colour key, the selected path tab and the step balloons. Every section sits on paper; only the footer title block is ink. Green and red are held back for pass and fail, and green appears only on passing figures. Type is Archivo on its width axis (expanded for display, condensed for lettering), Source Serif 4 for reading, Source Code Pro for commands.

The site was called "too basic" by the user, who chose the drawing's own vocabulary as the answer: part geometry, the frame, larger section heads, paced sections and drawn motion. Density follows the drawing, not a template: sections are paced as dense (tight, ruled tables), peak (the WPT result at full scale) and quiet (the absence band, with room around it). Motion is drawing: the assembly comes apart once on arrival, then the pen lines draw themselves in; figures lower on the page draw their leaders, wires and dimension lines as they scroll in.

The mark (three stacked isometric plates, the top one dashed) is **approved** (the user, 2026-12-03: "the logo is fine"). The name "The Service Manual Sheet" and the colour names below were proposed during the build and have not been confirmed by the user; they stand until the build contradicts them.

**Key Characteristics:**
- A framed drawing sheet: side rails with zone letters, a numbered 1-8 column strip, a title block with revisions.
- Exploded axonometric of nine plates, numbered 1 to 9, each with its own drawn geometry; the top plate dashed and empty; a Detail A ring leading to the source.
- Restrained, keyed colour: ink on paper at rest, subsystem hue only when lifted or on balloons and the key.
- Hairline-ruled, square-cornered parts: tables, frames and title blocks instead of cards.
- Archivo's width axis carries the voice: expanded headings, condensed caps lettering.
- No shadows, no gradients; depth is drawn, not lit.
- Dashed grey always means "not here" (not in 0.1, not yet).
- Figures are generated from `tools/drawings.py`, never hand-edited.

## Colors

A cool drafting white sheet in black ink, keyed by five subsystem hues that appear on balloons, the key and lifted plates, with the results site's pass, fail and blocking colours reserved for results.

### Primary
- **Spec Link Blue** (`blue`): the results site's link blue. Links, the focus outline (2px, 3px offset), the current page in the masthead, the active state of the Pixels plate, and comment colour (`blue-ink`) in code. `blue-wash` and `select` are its pale washes for the fallback active row and text selection.
- **Document Blue** (`doc`): the document subsystem's hue, and also the system's selected and confirmed state: the selected path tab, the pressed release target, a copied command's confirmation, a hovered Detail A tag, and the Get started step balloons. Its `doc-tint` lights the spec step being read.

### Secondary: the subsystem key
Each family carries a base (balloon fill and key dot), `-tint` (plate top), `-mid` (plate right face, and the active plate's top), `-shade` (plate left face, under the hatching) and `-on` (numeral on the balloon). A part opts in with its subsystem class, which maps the family onto local `--c`, `--c-tint`, `--c-mid`, `--c-shade`, `--c-on`.
- **Protocol Violet** (`proto` family): part 2, CDP and MCP.
- **Runtime Amber** (`run` family): parts 3 and 4, the accessibility tree and the event loop. Takes ink numerals.
- **Network Teal** (`net` family): parts 5 and 6, networking, workers and storage. Takes ink numerals.
- **Document Blue** (`doc` family): parts 7 and 8, CSS, DOM and HTML.
- **Engine Slate** (`eng` family): part 9, V8, the dark base plate. Its ramp is inverted (tint lighter than base) because the plate is drawn dark; its hatching is drawn in paper rather than ink.

### Tertiary: the title ink
- **Title Ink** (`title`): the footer title block, with `on-title` and `on-title-2`. The block re-binds `--ink`, `--ink-2`, `--rule` and `--blue` locally (a dark hairline and a pale link blue) so shared components read on it; those two values are local to the footer and are not root tokens.

### Neutral
- **Drafting White** (`paper`): the page and every reading surface. `paper-2` is the hover fill for tabs, nav links, targets and the Detail A tag band.
- **Drawing Ink** (`ink`): text, all linework, the sheet frame, the masthead and section rules. `ink-2` for secondary text, captions, zone strips and labels.
- **Hairline** (`rule`, `rule-strong`): table rows, column dividers, zone-strip cells, the copy button's border, the dashed note frame.
- **Absence Grey** (`absent`): dashed outlines of what is not there: the Pixels plate and its glyph, balloon and key dot, and the absent figure.
- **Plate Faces** (`face-left`, `face-right`): the resting faces of every plate and block.
- **Command Ground** (`code-bg`): command blocks and the Zig source column.

### Semantic (reserved)
- **Passing Green** (`pass`), **Failure Red** (`fail`), **Blocking Grey** (`block`): the results site's meanings, carried across by brand commitment. Only `pass` renders today: the WPT peak figure and its dimension bar, and the framework figures. `fail` and `block` are declared and reserved for the first result that needs them.

### Named Rules
**The Subsystem Key Rule.** A subsystem keeps one hue everywhere it appears (balloon, key dot, lifted plate and glyph, active row tint), and no subsystem may be green or red.

**The Ink At Rest Rule.** A plate is ink on paper until it is lifted. Colour is earned by interaction, not applied by default (the user: "too much color").

**The Pass-Fail Reserve Rule.** Green means passing, red means failure, grey means blocking; none of them is ever used decoratively.

**The One Paper Rule.** Every section sits on paper; the footer title block alone is ink, and it re-binds the ink tokens rather than restyling its children. Never tint a section ground.

**The Dashed Absence Rule.** A dashed grey outline means "not in this release". It is never a decorative border.

## Typography

**Display Font:** Archivo, variable on weight (100 to 900) and width (62% to 125%), self-hosted (with Helvetica Neue, Arial)
**Body Font:** Source Serif 4, self-hosted, shared with the results site (with Iowan Old Style, Georgia)
**Label/Mono Font:** Source Code Pro (with ui-monospace, SF Mono, Menlo), ligatures and contextual alternates off

**Character:** an engineering grotesque that stretches wide for headings and narrows for lettering, beside a calm reading serif. The pairing reads as a drawing sheet with prose notes, not a spec document and not a dev-tool terminal.

### Hierarchy
- **Display** (760, fluid to 4.5rem, line-height 0.95, width 112%, max 11ch): the home headline only, with "minus the pixels." in ink-2 at 420. The Get started sheet title uses the same voice to 4.4rem. Phones fix it at 2.45rem.
- **Section** (760, fluid 2.2rem to 4.1rem, line-height 0.98, width 112%, -0.03em): the larger section heads (Parts list, Detail A, measured, bill of materials, Not in 0.1, Get started), set in the display voice so each section reads as a sheet zone.
- **Peak** (770, fluid 3.2rem to 8.6rem, line-height 0.9, width 104%, tabular lining numerals): the WPT figure, the one oversized number; the denominator drops to 360 in ink-2 and, on phones, to its own line at 0.55em.
- **Headline** (700, fluid to 2.3rem, line-height 1.05, width 108%): Get started step headings (to 2.15rem).
- **Figure** (700, fluid to 2.6rem, width 96%, tabular lining numerals): measurement figures in the schedule; the denominator drops to 400 in ink-2.
- **Title** (700, 1.1rem, line-height 1.3): part names, bill-of-materials subheads; schedule row heads at 1.05rem.
- **Lede** (Source Serif 4, fluid to 1.2rem, line-height 1.5, 40ch): the hero lede; a second, quieter lede follows in ink-2.
- **Body** (Source Serif 4, 1.0625rem, line-height 1.6, measure 64ch): all prose, captions and the title block's colophon.
- **UI** (Archivo 550 to 650, 0.92 to 0.95rem): navigation, tabs, "more" links, table cells in schedules and bills of materials.
- **Label** (Archivo 650, 0.78rem, width 78%, 0.06em tracking, uppercase, ink-2): the lettering of the drawing: table column heads, figure captions, the sheet number, the Detail A tag, title-block field names. Zone letters are Archivo 700 at 0.78rem; the column-strip numerals are 650 at 0.72rem, width 80%.
- **Callout** (Archivo 650, 19px in the drawing's 790-unit viewBox, width 80%, 0.05em, uppercase): plate names in Fig. 1; plate sub-lines at 18px, 450, width 92%, ink-2; balloon numerals at 18px, 700 (22px on phones, where names hide). Get started figures letter their labels at the same callout size (20px names, 19px sub-lines) with file paths in Source Code Pro at 18px.

### Named Rules
**The Width Axis Rule.** Width carries hierarchy: expanded (104 to 118%) for display, section heads and the wordmark; condensed (78 to 90%) for labels, callouts and balloon numerals; normal for UI.

**The Serif Reads Rule.** Sentences a person reads are set in Source Serif 4; Archivo is for headings, lettering, controls and tabular data.

**The Tabular Figures Rule.** Every number in a table, balloon or figure uses tabular lining numerals.

**The One Peak Rule.** Only one number on the site is set at Peak size: the WPT result. Everything else stays at Figure or below.

## Layout

The page is a drawing sheet. `main` is a frame: 1.75rem side rails (`rail`) with 1.5px ink inner borders, and an 8-column numbered strip (1 to 8) across the top and again at the bottom edge, each cell divided by a hairline. Each section carries a zone letter on both rails: A to F on Sheet 1 (assembly, Detail A, measured, roadmap, Crane Weekly, bill of materials) and A to F on Sheet 2 (one per step, placed beside the step's balloon). The strip's height (`zones-h`) is subtracted from the sticky drawing so Fig. 1 still fills the viewport. On phones the rails go to zero, the frame borders drop, the strip shows four columns, and zone letters become small tabs at the section's top-left corner.

The home assembly is an 11:13 split (`minmax(0, 11fr) minmax(0, 13fr)`): one long text column (headline, install block, overview video slot, four ways to use it, parts list) beside the sticky drawing. The recurring grid elsewhere is a 5:7 split (`minmax(0, 5fr) minmax(0, 7fr)`): every section head (heading left, intro right, bottom-aligned), the Detail A spec and source columns, its footer, and the bill of materials. The Get started sheet is a 15rem sheet index beside the body, with small figures floated right of their step (26rem, 42% wide; unfloated at 56rem).

Pacing varies on purpose. Sections pad by `section` (3rem to 5.5rem); dense sections (Detail A, bill of materials) tighten to 2.5rem to 4rem; the roadmap and Crane Weekly hold the standard pad. The peak section sets the WPT result at full scale above a dimension bar. Sections are separated by a full-width 1px ink rule. Prose is held to 64ch; ledes to 40 to 44ch; part descriptions to 52ch.

The masthead is a sticky title-block strip 3.5rem tall (3.25rem on phones), split by vertical ink rules into the wordmark, the sheet number and three nav cells. On desktop the drawing is sticky beside the parts list, so plates lift beside the rows being read.

Breakpoints: at 68rem the assembly collapses to one column (hero, then drawing, then parts), the 5:7 splits stack, the title block goes to two columns and the sheet index becomes a two-column list. At 44rem the headline and install block lead the page (installation is the first thing a visitor sees, the user 2026-12-04), then the drawing, cropped to 20.5rem and held half assembled with balloons only (no names, larger numerals, no glyphs and no Detail A tag), the install platform switch goes 2 by 2 with Copy above the first line, Detail A stacks spec over source, schedules become stacked rows, the release-target switch becomes 2 by 2, the title block goes to one column, the sheet index hides, and the frame is reduced as above.

## Elevation & Depth

Flat. There are no shadows and no gradients; depth is drawn. The exploded view builds depth from axonometric geometry: each plate is a top face with a right face and a left face under 45-degree hatching (6px pitch, ink at 40%), and the part's own geometry is drawn as a thin ink line figure on the plate's top (glyph, 1.15px, 72% ink): the port pair of CDP and MCP, the accessibility tree, the event loop, the network, the storage cylinders, CSS, the DOM tree, the chip. A lifted plate lifts 14px along its leader, heavier linework (2.2px), its subsystem `-tint`, `-mid` and `-shade` faces, and its glyph turns to the subsystem hue at 1.7px. Plate glyphs and Detail A tags are hidden on phones.

`box-shadow` appears twice, and both times as linework, not elevation: the current nav link's 3px inset underline, and the double ring (paper, then ink) around an active part's balloon.

### Motion (drawn, not animated)
Reduced motion gets the settled drawing. Otherwise, after one authored arrival, pen lines draw themselves:
- **The assembly:** plates start stacked and separate (1300ms, `cubic-bezier(0.16, 1, 0.3, 1)`, all together after 150ms); callouts fade in one by one (420ms, 55ms apart from 1250ms), leaders draw in (520ms, same stagger), plate glyphs draw in (900ms, from 1350ms, 70ms apart), then the Detail A tag fades in at 2000ms and its leader draws (700ms from 2100ms).
- **On scroll:** a figure's leaders, wires and dimension lines draw as it enters the viewport (1000ms, wires 150ms later), and the WPT bar fills left to right (1400ms). Each draws once.
- **State:** a lift is 360ms; row tints, balloon fills and strokes are 180 to 200ms. Without script, or under reduced motion, everything is already drawn. `?still` settles all of it for captures.

### Named Rules
**The Drawn Depth Rule.** Depth comes from the drawing's geometry and hatching, never from light. If a surface needs to stand forward, rule it or draw it; do not shadow it.

**The Drawn Motion Rule.** Motion is the pen drawing, not an object moving: the assembly separates once, lines draw on and are done; nothing loops, bounces or follows the pointer. State changes are at most 360ms.

## Shapes

Square corners and hairlines. Frames, panels, tabs, tables, the sheet frame, the detail view and the title block are all square, ruled in ink (1 to 1.5px) or in `rule`. The only rounding is a 2px hairline radius on command blocks, the copy button and the focus outline. Circles are reserved for callout balloons (part balloons 2.1rem, step balloons 3rem, inline balloons 1.35rem) and the dashed Detail A mark. Dashed strokes mean absence (7 5 on plates and the absent figure at 8 6, 4 3 on balloons, 8 6 in the band drawing); the one exception that is not absence is the Detail A ring (7 5), a drafting convention for a view reference, always paired with its lettered tag. A dashed `rule-strong` frame marks a note. Dimension lines are 1.1px ink with extension lines at 0.8px in ink-2, and end in square ticks.

The mark (approved by the user, 2026-12-03) is three stacked isometric plates, the lower two filled, the top one dashed, scaled to the wordmark in the masthead and title block, and as the favicon (`favicon.svg`, `assets/mark.svg`) with its own light and dark colours.

## Components

### Navigation (the masthead)
- **Character:** the top strip of a drawing's title block.
- **Style:** paper ground, 1px ink bottom rule; the wordmark cell (the mark plus CRANE at 800, width 118%) is ruled off on the right; nav cells are ruled off on the left in `rule`.
- **States:** hover fills `paper-2`; the current page turns link blue with a 3px inset underline.
- **Mobile:** the sheet number hides; nav cells tighten to 0.55rem padding.

### Sheet frame, zones and column strip
- **Character:** the border of a drawing sheet.
- **Rails:** 1.75rem side margins ruled in 1.5px ink; a zone letter (Archivo 700) sits at the top of each section on both rails, over a 1.5px ink rule.
- **Strip:** 8 cells numbered 1 to 8, label-size, in ink-2, hairline-divided, ruled in ink along the top and the bottom. Decorative (`aria-hidden`).

### Install block (the primary action)
- **Character:** the first instruction on the sheet: the README's nightly install, set where the hero's action would be (the user, 2026-12-04: "one of the first things people see").
- **Shape:** a heading row (Install the nightly, and the newest tag in label type), a four-cell platform switch in a 1px ink frame, then the command block in the same frame: `tag` and `target`, a `base` URL, two `curl -fLO`, the SHA-256 check (shasum on macOS, sha256sum on Linux), `tar -xzf`, `crane --version`. Copy sits top right over the short first line.
- **States:** the selected platform fills document blue; script fills the newest `nightly-*` tag from GitHub's releases API and the platform guessed from the visitor's OS. Without script, macOS arm64 and the tag the page was written with.

### Overview video slot
A 16:9 dashed frame with a dashed play triangle (dashed means not yet, as on the Pixels plate) and a caption, "Fig. 2 · Overview video, in production". Setting `data-youtube` on the figure to an 11-character video id makes site.js replace the frame with a privacy-enhanced YouTube embed; nothing else changes.

### Four ways to use it
Four articles in the assembly column, each a heading with an inline balloon (keyed: MCP and CDP in the protocol hue, embedding in the engine hue, the CLI in ink), one sentence, its commands and a "full recipe" link to Get started: the command line, an AI agent over MCP, Playwright or Puppeteer over CDP, a Zig or C program.

### Roadmap (0.1, then 0.2)
A 1.5px ink frame split in two milestones. Each opens with its version at display scale (0.1 in ink at 780; 0.2 in ink-2 at 420) and a title. 0.1 states its gate (0 blocking WPT files, green on the figure) and lists its requirements; 0.2 opens with the Pixels plate figure (approximate layout) and lists what follows; a closing line names what comes later. Status marks are drawn circles: filled (done), half-filled (in progress), dashed in absence grey (to do), with a legend. Content comes from `docs/roadmap.toml`, dated.

### Crane Weekly
The series as plates: a three-column grid, newest episode spanning two columns and two rows, the rest in order; each a 16:9 cover (the episode's own thumbnail, WebP, 1px ink frame), "Episode n" in label type, the title, the dates it covers and, where the episode's post copy gives one, a sentence. Each links to the episode on YouTube within the playlist. Hover lifts the cover 4px.

### Command block and copy button
- **Style:** `code-bg` with a 1px `rule` border and 2px radius; commands in Source Code Pro at 0.86rem, comments in ink-2, keywords in `blue-ink`.
- **Scroll:** the command is in its own column and scrolls horizontally beside Copy, never under it; on Get started a command block starts below the step's floated figure.
- **Copy:** a small uppercase Archivo button at the block's top right, paper with a `rule-strong` border; hover darkens the border to ink; on success it turns document blue, not green, because green means passing. Hidden without script.

### Parts list
- **Character:** the drawing's key, read beside it.
- **Row:** a balloon column (2.4rem) beside name, description and spec/test references, ruled in `rule` below.
- **Balloon:** filled in its subsystem hue with the `-on` numeral; the Pixels balloon is dashed absence grey.
- **Active:** hovering or focusing a row, a plate or a balloon lights the row in its subsystem `-tint` (180ms), rings the balloon in paper and ink, and lifts the matching plate. While a row is read beside the sticky drawing, the row nearest the viewport's middle lifts its plate.
- **Key:** a row of subsystem dots, with a dashed dot for "Not in 0.1".

### Exploded view, Fig. 1 (signature)
Nine plates on a dash-dot centre axis, each a focusable button with a leader line ending in a dot, a balloon, an uppercase callout name and a sub-line, and its own drawn geometry on the top face. At rest plates are paper with grey faces and ink hatching under ink linework (1.4px); a lifted plate takes its subsystem's tint, mid and shade faces; the Pixels plate is unfilled, dashed in absence grey with a dotted glyph, and turns link blue when active. A lettered Detail A ring (dashed, with a leader and a tag; the tag fills document blue on hover or focus) points from the DOM plate to the spec-beside-source section. Focus-visible thickens the balloon ring to 3.5px. A caption line (Fig. 1, and the dated run it was measured against) sits under a `rule` at the drawing's foot.

### Detail A (spec beside source)
- **Frame:** 1.5px ink border; the head is a `paper-2` band under a 1px ink rule carrying a dashed round mark, the detail's label and the source link.
- **Body:** spec steps (numbered in document blue, serif text) beside Crane's Zig on `code-bg`, row by row, ruled in `rule`; hovering a step tints both cells `doc-tint`. Source lines wrap rather than scroll.
- **Foot:** two notes under a 1px ink rule, split 5:7.

### Measurement: the peak and the schedule
- **Peak:** the WPT result at Peak size in passing green with a dimension bar beneath: a 2.75rem bar in a 1.5px ink frame, its passing share filled green, bracketed by dimension lines (1px ink end ticks, uppercase condensed Archivo caption) and a leader to the remainder note. The bar fills on scroll.
- **Schedule:** Archivo rows ruled in hairlines, a 1.5px header rule, row heads at 26% width with serif small print, big tabular figures (passing figures in conformance green), a "beside it" comparison list and a dated run link. The caption sits below, in serif. On phones each row stacks.
- The same schedule pattern, on paper, lists the bill of materials, whose paths break only at `/` and `_`.

### Small figures (Get started 2.1 to 2.3, the roadmap's Pixels plate)
Generated isometric blocks, ports, wires and leaders in the plates' own drawing vocabulary: 2.1 the archive drawn apart, 2.2 one process with two ports, 2.3 three ways in (Playwright over CDP, an agent over MCP, a program with libcrane). Balloons are keyed only where a subsystem is meant; labels at callout size, paths in mono. The roadmap's 0.2 figure is the Pixels plate dashed, dimensioned clientX 0 and clientY 0. Leaders, wires and dimension lines draw on scroll. A caption in label type sits under a `rule`.

### Title block (footer)
A five-column grid (2fr, then four 1fr) on title ink: the wordmark and colophon, then Status, Source, Evidence and Sheet fields, each headed by a label and divided by a dark hairline. Below, a full-width revision table (Rev, Date, Build) lists the last three nightlies as revisions C, B, A, each linking its release; script refreshes it from the releases API, and the markup carries the last known three. Two columns at 68rem, one at 44rem.

### Get started steps
Each step opens under a 1.5px ink rule with a 3rem document blue balloon beside its headline (2.5rem on phones, stacked). Sub-steps carry inline balloons in their subsystem hue. The release-target switch is a row of square monospace cells in an ink frame, pressed filling document blue (2 by 2 on phones). Notes are dashed `rule-strong` frames with a label title; a warning turns the frame solid ink. A step's figure floats to its right.

## Figure workflow

Figures are generated, not drawn by hand. `python3 tools/drawings.py` writes Fig. 1 (`fig1`), the absent plate (`fig3`) into `index.html` and Figs. 2.1 to 2.3 (`fig21`, `fig22`, `fig23`) into `get-started/index.html`, between `<!--name:start-->` and `<!--name:end-->` markers, so pages stay plain HTML with no build step. All figures use the mark's projection (2:1 dimetric: x = ox + (u - v), y = oy + (u + v)/2 - z). The same run stamps `site.css?v=` and `site.js?v=` in both pages with an 8-character hash of the two files, so browsers never serve a stale copy. Edit the Python, rerun it, and commit the regenerated pages; never edit between the markers. Run it again after any change to `assets/site.css` or `assets/site.js`.

## Do's and Don'ts

### Do:
- **Do** put every new surface on paper; keep colour to the subsystem key, balloons, the selected path and step balloons, and never tint a whole section.
- **Do** leave plates ink on paper at rest and let the subsystem hue appear only when lifted.
- **Do** key anything about a subsystem to its hue family (`proto`, `run`, `net`, `doc`, `eng`) across balloon, key and lifted plate.
- **Do** draw absence as a dashed absence-grey outline, and say in words what is absent.
- **Do** build structure from ink and hairline rules, square corners and ruled tables: schedules, frames, zone strips and title blocks.
- **Do** give a new figure its own drawn geometry in the plates' vocabulary, generated from `tools/drawings.py`, with leaders and dimension lines that draw on scroll.
- **Do** set reading text in Source Serif 4 at 64ch and lettering in condensed Archivo caps at 0.78rem.
- **Do** keep every figure in tabular lining numerals, with its run and date beside it.
- **Do** use the approved mark as drawn: three plates, the top one dashed, never filled.

### Don't:
- **Don't** use shadows, gradients or rounded cards; depth is drawn, and corners are square except the 2px hairline radius and the circular balloons.
- **Don't** use green, red or blocking grey for anything but pass, failure and blocking, and never give a subsystem a green or red hue.
- **Don't** use a dashed outline as decoration; dashed means not here (the Detail A ring is the one drafting-convention exception).
- **Don't** add motion that loops, bounces or follows the pointer; motion is the assembly settling, pen lines drawing on once, and state changes of at most 360ms. Reduced motion gets the settled drawing.
- **Don't** set a second number at Peak size, or section heads smaller than the Section role.
- **Don't** reach for the category's split hero with a terminal card, a three-up feature grid, dark neon or terminal costume.
