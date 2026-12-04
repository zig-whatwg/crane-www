# Design pass 05: typography, layout, colour, motion, bolder/quieter, distill

Target: `.impeccable/mocks/proto2/paths/index.html` ("Four paths"), inspected 2026-12-04 at 1440x900 and 390x844
(first viewport and full page, `?still`), with computed styles read from a headless Chrome probe and the
impeccable detector (`detect --scope type`, `--scope layout`, and the full scan). This report covers only the
diagnostic parts of typeset, layout, colorize, animate, bolder, quieter and distill. It ends with a proposed type
scale and spacing scale for the final build.

Page length: 8,469 px at 1440 (9.4 screens) and 13,175 px at 390 (15.6 screens).
Section heights at 1440: hero 1419, use 1172, results 809, spec 918, parts 1071, roadmap 926, weekly 1238,
closing 608, footer 247. At 390: hero 950, use 1406, results 1833, spec 1596, parts 2260, roadmap 1731,
weekly 2130, closing 656.

Severity: P0 = blocks shipping, P1 = a visible defect or a failure for a whole class of visitor, P2 = weakens the
page's goals, P3 = polish.

---

## Ranked findings (all lenses)

| # | ID | Sev | Where | One line |
|---|----|-----|-------|----------|
| 1 | C1 | P1 | `--eng-tint` (l.44), `.pc.is-active` (l.337) | The active V8 cell becomes a light-grey slab: ink text 2.90:1, links 1.77:1 |
| 2 | L1 | P1 | `.code pre` in all four panels (l.159, l.599) at 390 | Every panel code block scrolls sideways on a phone. The CLI block's comments are cut to a lone `#` |
| 3 | T1 | P1 | whole stylesheet | No type scale: 49 family+size pairs, 29 Archivo sizes, 13 of them between 12.2 and 16 px |
| 4 | T2 | P1 | `.seg .t` (l.196), `.panel h3` (l.216), `.num` (l.263), `.ms-h .ver` (l.392) | Hierarchy inversions: the tab label is larger than the panel title, "0.1" is larger than its section h2, and proof figures are smaller than both |
| 5 | M1 | P2 | `.exploded .plate.is-active` (l.363-365) | A hovered plate moves itself 16 px out from under the pointer, so it flickers at the edges |
| 6 | L2 | P2 | `.band.calm` (l.177), `.head.split` | Five sections in a row open the same way on the same 80/80 beat, so evidence, code, parts, roadmap and video all get equal weight |
| 7 | B1 | P2 | proof strip `.num` | The page's central claim, measured in public, gets the smallest display figures and the shortest section |
| 8 | C2 | P2 | `.pc.is-active` with `g-proto` etc. | A hovered cell floods with colour (magenta, amber, cyan): a small coloured band, against the user's "accents only" |
| 9 | C3 | P2 | `--doc` (l.43) vs `--blue` | The "Document" category is link-blue (1.13:1 apart), so badges 7 and 8 read as links or the selected state |
| 10 | T3 | P2 | `.ep p` (l.445) overrides `.ep-meta` (l.441) | Cascade bug: episode meta renders at 15.2 px with 6 px top margin, not the intended 13.4 px and 12 px |
| 11 | L3 | P2 | `.proof` / `.cell` (l.258-288) | The memory cell sets the row height, leaving roughly 150 px holes in the other three cells |
| 12 | D1 | P2 | `.panel h3` vs `.seg .d` | The panel title repeats the selected tab's description word for word, at 30 px, right below it |
| 13 | D2 | P2 | `.video` placeholder (l.165-172) | An empty 1040x585 frame is the largest object on the page until the video exists |
| 14 | L4 | P2 | `.eps` (l.425) | Weekly grows by one episode a week. At 390 it is already 2,130 px of covers |
| 15 | L5 | P2 | `.head.split` 5:7 vs `.spec-cols` 5:6 vs `.parts` 4:8 | Three different column lines inside one wrap; near-misses of 18 px and 91 px |
| 16 | T4 | P2 | `.spec-tag .label` (l.294-296), `.video figcaption` | File paths and links set in uppercase: `SRC/DOM/MUTATION.ZIG` misstates a case-sensitive path |
| 17 | C4 | P2 | `.vs div.me` (l.275) | Crane's frameworks row is green and Chrome's is not, though Chrome passes more |
| 18 | L6 | P2 | `.parts` (l.317-321) | The drawing column is about 250 px taller than the grid, so `sticky` never engages and the right column ends early |
| 19 | D3 | P2 | `figure.ports` in the CLI panel (l.603) | The port drawing repeats the "Ports" row beside it, and only one of the four panels has a figure |
| 20 | T5 | P2 | `.method`, `.gate`, `.approx p`, `.pc p`, `footer p` | The serif is used at 13.4-15 px for side notes and the sans for lists in the same box. The jobs of the three faces drift |
| 21 | L7 | P3 | `.code pre` Puppeteer line at 1440 | One code line overflows even on desktop (685 > 622 px) |
| 22 | T6 | P3 | `link rel=preload` (l.10-11) | Source Code Pro, which sets the install command in the first viewport, is not preloaded. No fallback metric overrides |
| 23 | Q1 | P3 | `.seg` | The switcher is the loudest object after the h1 (800 weight, 118% width, 39 px, plus wash and ring) |
| 24 | M2 | P3 | `.hero-mark` settle 1.4 s | The one authored motion is right in kind. It runs long and is not checked against a static first paint |
| 25 | D4 | P3 | `.slot-mark` | A third Crane mark within the first 1.5 screens |
| 26 | B2 | P3 | `.closing h2` (l.451) | The closing call to action is smaller (43 px) than every section h2 (50-58 px) |
| 27 | L8 | P3 | `.legend` (l.996) | The roadmap's status key comes after both columns, so the symbols are met before they are explained |
| 28 | T7 | P3 | `table.br td`, `.vs span`, `.num` | Two numeric voices: big figures in Archivo, small figures in mono |
| 29 | L9 | P3 | `.closing > .wrap > p`, `.paths .head p` at 390 | Centred paragraphs of 3-5 lines |

---

## 1. Typography (reference/typeset.md)

**Faces and their jobs.** There are three faces, each with a clear primary job:
- Archivo (variable weight and width) for display, headings, UI, labels and data. Width is used at 78% (caps labels), 100% (UI), 108-118% (headings, brand, tabs).
- Source Serif 4 for prose: lede, section intros, panel copy, spec steps.
- Source Code Pro for anything literal or copyable.

This is a sound system, and the serif keeps a tie to the results site's "Living Standard" world. The drift comes at the edges. See T5.

**Hierarchy, computed at 1440:** h1 86.4 / section h2 49.6 (paths 57.6, closing 43.2) / tab label 39.0 / proof figure 38.6 / version "0.1" 51.2 / panel h3, episode h3 and slot h2 30.4 / memory figures 29.4 / body 17 / UI 15.2 / meta 13.4-14.4 / labels 12.5. The detector's `flat-type-hierarchy` finding (h2 13.4 px) comes from the footer's column h2 and is a false positive. Its `undersized-ui-text` hits on `.num .of` (8.8 px) are also false positives: computed, it is 17.6-21.2 px.

**Measure:** good at 1440. Lede 62 cpl, section intros 48-61, panel copy 49, spec-foot 63. At 390 it is 32-41 cpl, acceptable for a phone. The exceptions are `.pc p` at 24 cpl in 217 px cells (desktop, 4-line ragged paragraphs) and `.back dd` at 31 cpl.

### T1 · P1 · No type scale
- **Where:** stylesheet lines 13-488. 38 `font-size` declarations, 11 different `clamp()` formulas for headings, and rem values 0.72, 0.76, 0.78, 0.8, 0.82, 0.84, 0.86, 0.88, 0.9, 0.92, 0.93, 0.94, 0.95, 0.98, 1, 1.0625, 1.06, 1.1, 1.12, 1.3, plus px 17, 19, 20, 22.
- **What:** computed, there are 49 distinct family+size pairs. Archivo alone has 29 sizes, and 13 of them fall between 12.2 and 16.0 px, with adjacent steps 1-3% apart.
- **Why it matters:** steps that small cannot carry different jobs. A note at 13.4, a run line at 13.8, a done-list item at 14.1 and a cell note at 14.4 look like the same size set carelessly. A site whose claim is precision ("the spec-faithful engine") should not show it. It also makes the final build unmaintainable, and DESIGN.md (still the retired Exploded View ramp) matches none of it.
- **Fix:** adopt the role scale in section 8 (9 text roles, 2 code sizes). Every selector maps to a role token, and DESIGN.md is rewritten from those tokens.

### T2 · P1 · Hierarchy inversions in the 30-51 px band
- **Where:** `.seg .t` 39 px (l.196) vs `.panel h3` 30.4 (l.216). `.ms-h .ver` 51.2 (l.392) vs `#roadmap h2` 49.6. `.num` 38.6 (l.263) vs both.
- **What:** six roles with different jobs share the 29-51 px band: tab label, panel title, proof figure, version number, episode title, placeholder title. The tab's label is larger than the title of the panel it opens. The roadmap's "0.1" is larger than the section heading above it. The proof's headline figures (1,908,500) are smaller than a tab label and a version number.
- **Why it matters:** a squint test of the middle of the page shows CLI/MCP/CDP/Zig/C and "0.1/0.2" as the strongest marks after the h1, not the evidence. That is the opposite of the positioning: "Conformance ... are the proof under that claim".
- **Fix:** tab label at the h3 role (22→28 px). Version numbers and proof figures share one `--fs-figure` role that is never above the h2 maximum. Panel h3 is hidden visually (see D1) or set at the h3 role.

### T3 · P2 · Episode meta is overridden by `.ep p`
- **Where:** `.ep p { margin-top: 6px; font-size: 0.95rem; line-height: 1.5; max-width: 56ch }` (l.445) matches `p.ep-meta` with higher specificity (0,1,1) than `.ep-meta` (0,1,0, l.441).
- **What:** computed `.ep-meta` is 15.2 px with 6 px top margin, not the 13.4 px and 12 px that were written. "Episode 6 · Nov 26 – Dec 3, 2026" sits almost on the cover and is the same size as the description.
- **Fix:** scope the description as `.ep > p:not(.ep-meta)`, or give it a class (`.ep-desc`).

### T4 · P2 · Literals and links in uppercase
- **Where:** `.spec-tag .label` (l.294-296: "DOM STANDARD § 4.2.5 · PRE-INSERT", "SRC/DOM/MUTATION.ZIG, LINES 785 TO 813"), `.video figcaption.label` (the "CRANE WEEKLY" link), `.soon`.
- **What:** `.label` applies `text-transform: uppercase` to a file path and to links.
- **Why it matters:** `mutation.zig` is a case-sensitive path. A spec-faithful site misquoting a filename is a small credibility leak, and uppercase links are harder to read and to recognise as links.
- **Fix:** keep caps labels for non-interactive headers ("THE DOM STANDARD", "WHAT YOU GET BACK"). Set the spec tag in mixed case: the spec section in sans 14 and the path in mono 14 (`src/dom/mutation.zig#L785-L813`). Set the figcaption link in mixed case.

### T5 · P2 · The three faces' jobs drift at the edges
- **Where:** `.method` serif 13.4 px (l.287), `.pc p` serif 14.9, `.gate`/`.approx p` serif 15.2-15.7 beside `.items`/`.later`/`.done-list` sans 14.1 in the same roadmap column, `.cell .note` sans 14.4 directly above `.method` serif 13.4.
- **What:** inside one proof cell the note is sans and the method is serif, at nearly the same size. Inside one roadmap column, prose is serif and list items are sans.
- **Why it matters:** Source Serif's hairlines thin out at 13 px light-on-dark. The mixed pairs read as inconsistency, not as a system.
- **Fix:** one rule. Serif for running prose at 17 px (body) and 15 px (`--fs-body-sm`, only for paragraphs of 2+ sentences). Sans for notes, methods, meta, list items, captions and keys, at 14 px. Mono only for literals. Under that rule `.method`, `.pc p` (single sentences), `.drawing figcaption` and `footer p` move to sans 14, and `.gate`/`.approx p` stay serif at 15.

### T6 · P3 · Font delivery
- **Where:** l.10-11 preload Archivo and Source Serif latin. Source Code Pro is not preloaded, though `.install pre` (the first-viewport install command) uses it.
- **What:** the install line paints in Menlo/SF Mono and then swaps, which reflows the box. There are no `size-adjust`/`ascent-override` fallback faces, so the swap of the 86 px h1 from Helvetica Neue to Archivo at 116% width is a large reflow.
- **Fix:** preload `source-code-pro-latin.woff2` (22 KB) and drop the Source Serif preload if needed: the lede can swap without harm. Add metric-matched fallback `@font-face` rules for Archivo (from Arial) and Source Code Pro (from Menlo).

### T7 · P3 · Two numeric voices
- **Where:** `.num`, `.duo .num` (Archivo tnum) vs `table.br td`, `.vs span:last-child` (mono 12.8).
- **What:** the same kind of figure (a count, a percentage) appears in two faces within one card.
- **Fix:** all figures in Archivo with `tabular-nums lining-nums`. Mono only for ports, paths, commands and identifiers.

**What works (keep):** the two-weight h1 ("The browser," 780 ink / "minus the pixels." 400 ink-2), which says the tagline's meaning in type. Body 17 px serif at line-height 1.6 on dark. Tabular numerals in the proof. `text-wrap: balance/pretty`. Archivo's width axis as the display voice.

---

## 2. Layout (reference/layout.md)

**Squint test, 1440:** h1 → install box → empty video frame → the four tab labels → (proof, spec, parts, roadmap all similar grey masses) → Weekly covers (the brightest pixels below the fold) → closing. The primary path (install, choose a way) reads. The evidence does not stand out from the sections around it.

**Grid:** `--wrap` 1200 px with 16/32 px gutters. Splits: head 5fr:7fr, panel 5fr:7fr, spec 5fr:6fr, parts 4fr:8fr, proof 1.3:1:1:1.25, road 1:1, eps 3 columns, footer 2:1:1:1. Centred columns: lede 60ch (609 px), hero install 860, video 1040, closing install 780.

**Spacing:** 36 distinct px values for padding/margin/gap (1-120). Values like 7, 9, 11, 15, 22, 26, 30, 34, 44, 104 and 112 have no system behind them.

### L1 · P1 · Code blocks overflow on phones
- **Where:** `.code pre` (l.159). Measured at 390: CLI 435>310 px, Claude Code 379>310, Playwright 605>310, Puppeteer 685>310, zig fetch 524>310, main.zig 516>310.
- **What:** every copyable line in the switcher scrolls sideways with no visible cue. In the CLI block (l.599) the comments are padded to column 37, so at 390 only a cut-off `#` shows at the right edge: "# open a page" and "# every switch" are invisible.
- **Why it matters:** the four ways to use it are the page's routing core, and a phone visitor sees cut-off recipes. The install box already solves this (`.ln` with hanging indent and `<wbr>`).
- **Fix:** below 640 px, give the CLI block comment-above layout (`# open a page` on its own line, then the command) with no padding to column 37. Set `white-space: pre-wrap; overflow-wrap: anywhere` with a 2ch hanging indent on single-line commands (`claude mcp add`, `zig fetch`, the connect lines), as `.ln` does. Keep `main.zig` scrolling, since multi-line code must keep its line breaks. Give it a right-edge fade mask so the scroll is visible.

### L2 · P2 · One beat, five times
- **Where:** `.band.calm` 80/80 px (l.177) on results, spec, parts, roadmap and weekly. Each opens with the same `.head.split` (h2 left 5fr, grey serif paragraph right 7fr, bottom-aligned) and a 1 px rule.
- **What:** five consecutive sections share the same padding, opening, heading size and rule. This is the layout reference's "one spacing value repeated until everything has equal weight". The hero (72/96), paths (112/120) and closing (96/104) differ, but by unrelated amounts.
- **Why it matters:** the proof (credibility), the spec beside code (the claim made visible), and the roadmap and Weekly (context) get identical emphasis. Section pacing should follow product priority.
- **Fix:** three section tempos from the spacing scale: `--section-lead` (paths and proof: 128/112 desktop, 80 mobile), `--section` (spec, parts, roadmap: 96/64), `--section-tight` (weekly, closing: 80/56). Let the proof drop the split head and sit under a single-column head with the figures directly beneath. Let the spec keep the split head. Join parts and spec visually (no rule between them, since the drawing's ring A links to the spec).

### L3 · P2 · Holes in the proof strip
- **Where:** `.proof` (l.258-260), `.cell` flex column with `.run { margin-top: auto }` (l.288).
- **What:** at 1440 the memory cell (h3, duo, "slower", a 5-row table, method, run) sets the row height at about 510 px. WPT, Frameworks and MCP each carry about 130-170 px of empty space between their method line and their run line (d03 in the shots).
- **Why it matters:** the strip looks unfinished, and the empty space is in the strongest cells.
- **Fix:** give every cell the same skeleton: label, figure, one-line note, method, run. Move the five-browser table out of the cell, either to a full-width row under the strip (5 columns: browser / memory / time) or into a `<details>` "By browser". The perf page already has it, but the range alone hides that Ladybird is closest. Then align the run lines with `grid-template-rows: subgrid` (or a fixed internal grid) so the method and run lines line up across cells.

### L4 · P2 · Weekly is unbounded
- **Where:** `.eps` (l.425-447), six `li.ep`.
- **What:** the latest episode spans 2x2, with five more covers. At 390 every cover is full-width 16:9 (2,130 px of section). One episode is added every week.
- **Why it matters:** in a year this is a 50-cover wall at the bottom of the home page, and on phones it already is.
- **Fix:** show the latest (2x2) and the three before it, then a text list of older episodes or the playlist link ("All 6 episodes"). At under 560 px: the latest as a cover, the next three as compact rows (a 120 px thumbnail left, number, title and date right).

### L5 · P2 · Three column lines in one wrap
- **Where:** `.head.split` 5:7 (l.179) puts the intro paragraph at x=648 (1440). `.spec-cols` 5:6 (l.298) splits at x=666. `.parts` 4:8 (l.318) starts the grid at x=557.
- **What:** the spec's column line sits 18 px right of the intro paragraph above it. The parts grid starts 91 px left of its intro. Near-misses read as error.
- **Fix:** a 12-column grid with a 24 px gap. Every two-part split uses the 5|7 line: head intro, panel code, spec source column, parts grid (drawing 5 columns, grid 7 columns; it is 3 columns of cells at 7/12 = 690 px, 230 px each, close to today's 254). The proof strip uses equal quarters.

### L6 · P2 · Drawing column longer than the grid
- **Where:** `.parts` (l.317), `.drawing { position: sticky }` (l.320), `svg.exploded { max-height: 640px }`.
- **What:** at 1440 the grid is about 535 px tall and the drawing plus caption and key about 790 px. The grid ends about 250 px before the drawing (d05), so `sticky` has no room to act.
- **Fix:** cap the drawing to the grid height (`max-height` about 520 px at 1440; the viewBox scales) and move the key into the caption line. Or let the grid's cells grow to the drawing's height, but that adds air to cells that are already sparse. Prefer the first. Remove `sticky` unless the grid becomes taller than the drawing.

### L7 · P3 · Puppeteer line overflows at 1440
- **Where:** `.code pre` in `#use-cdp`, 685 > 622 px.
- **Fix:** break after `connect(` (`puppeteer.connect({\n  browserURL: "…"\n});`), or let the code column take 7/12 of the full panel width (see L5).

### L8 · P3 · Roadmap legend after the content
- **Where:** `ul.legend` (l.996) below `.road`.
- **Fix:** move it into the head row or the top of the box. The symbols are met in the first list item.

### L9 · P3 · Centred multi-line paragraphs
- **Where:** `.closing > .wrap > p` (4 lines at 1440, 5 at 390), `.paths .head p` (3 lines at 390).
- **Fix:** shorten to 2 lines (copy lens), or left-align below 720 px.

**Section notes**
- **Centred hero (keep):** mark → h1 → lede → install → meta is a clear, calm order. At 1440x900 the install box is fully in the first viewport (y 526-666) and the video frame's top edge shows at y 769, which invites the scroll. At 390x844 the install box and both meta links are visible (y 405-640). The install box (860) and video (1040) use different widths. Fine, but tokenise them.
- **Switcher panel (keep the structure):** stacking the panels in one grid cell with `visibility: hidden` above 900 px keeps every tab at 625 px with no jump. That is good. Below 900 px panels are `display: none` and heights differ (about 1,024 vs 1,092), which is acceptable. The CLI panel has about 120 px of dead space at its foot at 1440.
- **Spec/code (keep):** the row-per-step table is the clearest expression of the claim on the page. At 390 the dashed rule between step and source works.
- **Parts + drawing:** see L6, C1, C2, M1.
- **Roadmap:** the 0.1 column ends about 90 px before the 0.2 column (done list vs approx box). Acceptable.
- **Weekly:** see L4. At 1440 the latest's description ends about 100 px above row 3, leaving a pocket.
- **Closing band:** the repeated install line is by the user's decision. The three buttons have one primary. Good.

---

## 3. Colour (reference/colorize.md)

**Roles today:** paper #16171a, raised #1d1f23 / #1a1b1f, ink #e8e6e0 (14.4:1), ink-2 #a8aab0 (7.7:1). Rules #34373c (1.5:1) and #4f535a (2.3:1). Blue #8fb8f0 (8.8:1) for links, the selected tab, focus, the drawing's ports, spec-step hover and the detail tag. Green #79c07d (8.2:1) for pass figures, the meter, done dots, the gate's "0 files" and Copy's done state. Five category hues for the parts: proto (oklch 0.72 0.15 320, magenta), run (amber), net (cyan), doc (blue), eng (grey).

**Within the user's restraint:** blue and green do real jobs: action and state, and pass, matching the results site's green = passing. The ground is genuinely neutral and there are no bands, gradients or glows. The five-hue category system is the one place colour goes beyond "small accents": it adds the badges, a key, plate tints and cell floods.

### C1 · P1 · The V8 cell becomes unreadable when active
- **Where:** `--eng-tint: oklch(0.62 0.025 262)` (l.44), applied by `.pc.is-active { background: var(--c-tint) }` (l.337) and the plate's `.top` fill.
- **What:** every other tint is L 0.33-0.38. The engine tint is L 0.62, a light grey. Hovering or focusing the V8 cell gives ink text on it at 2.90:1 and blue links at 1.77:1 (shot `hov9`). This is a WCAG AA failure in the keyboard focus state too (`focusin` drives it).
- **Fix:** `--eng-tint: oklch(0.34 0.012 262)`, `--eng-mid: oklch(0.42 0.015 262)`, `--eng-shade: oklch(0.48 0.018 262)`, in line with the other families. Better still, apply C2.

### C2 · P2 · Category hues flood the active cell
- **Where:** `.pc.is-active` (l.337), `.exploded .plate.is-active .top/.left/.right` (l.366-368), `.key` (l.323-326), `.pc .b` badges (l.333).
- **What:** hovering a part fills its whole 254x185 cell with that category's tint, e.g. a saturated aubergine block for CDP and MCP (shot `hov2`). Magenta (hue 320, C 0.15) is the most dev-tool-neon colour on the page.
- **Why it matters:** the user ruled "small accents only (links, the selected control, status marks), no coloured bands". A flooding cell is a small band. The five categories are named only in the key and do no work the numbers 1-9 don't already do.
- **Fix:** drop the five-family system, or reduce it to marks only. The default state is monochrome: badges are ink outlines with the number, and plates are as drawn. The active state is shared: the cell gets `--raised` plus a 2 px ink (or blue) inset line on the left, the badge fills ink, and the plate lifts with its top in `--blue-wash` and a blue stroke. This is the same language as the selected tab, so "selected" means one thing site-wide. If the categories stay, keep them in the badge dot only, never in a background.

### C3 · P2 · "Document" is link-blue
- **Where:** `--doc: oklch(0.74 0.12 255)` (l.43), parts 7 and 8 (l.933, 938), key "Document".
- **What:** doc blue vs link blue is 1.13:1, so effectively the same colour. Filled blue badges 7 and 8 sit beside blue underlined links and the blue selected tab.
- **Fix:** resolved by C2. Otherwise move doc away from 255.

### C4 · P2 · Colour flatters Crane in the frameworks comparison
- **Where:** `.vs div.me span:last-child { color: var(--pass) }` (l.275).
- **What:** Crane's "19,672 / 19,692" is green and Chrome's "19,792 / 19,804" is ink, so Crane's row reads as the winner. Chrome passes more tests (99.94% vs 99.90%).
- **Why it matters:** this is principle 5, "honest about trade-offs". The figure above it is already green as a pass count.
- **Fix:** both rows in ink. Keep green for the headline figure only, which means "passing".

**Contrast checks (computed):** ink-2 on paper 7.72, on raised 7.11, on blue-wash 6.25. Blue on paper 8.78, on blue-wash 7.11. Green on paper 8.24. `--absent` dashed outlines on paper 4.14 (graphics: passes 3:1). Tints with links: proto 5.94, run 4.92, net 5.62, doc 6.00 (pass), eng 1.77 (fail, C1). `--rule-strong` 2.32:1 as the border of Copy, the tabs and the boxes: these controls are identified by their text, so 1.4.11 does not strictly apply, but the selected tab's 1.5 px blue ring (8.8:1) carries the state. Good.

**Content colour:** the Weekly covers are user-made art. Episode 1's saturated blue and yellow cover is the loudest colour on the page. It is content, not chrome; note it for the user, don't restyle it.

---

## 4. Motion (reference/animate.md)

**Inventory:**
- the hero mark settle (top plate −9 px, middle −4 px, 1.4 s, ease-out expo, 0.15 s delay)
- link underline colour 0.2 s
- the `.more` arrow nudge 3 px 0.3 s
- nav, Copy, tab and cell background/colour 0.2 s
- plate lift 16 px 0.36 s
- spec-step hover wash 0.2 s
- Weekly cover `scale(1.02)` 0.6 s and the play-button inversion
- smooth scroll for anchors and plate clicks

Reduced motion removes all animations and transitions. `?still` removes the settle.

**The one authored motion:** the plates settle onto each other, which is right. It comes from the mark itself, it says "layers of an engine, assembled", and it is small, single and over before the reader reaches the lede. It passes the reference's test: it is specific to this product, not a generic fade-and-rise.

### M1 · P2 · Hovered plates move out from under the pointer
- **Where:** `pointerenter`/`pointerleave` on `.exploded .plate` (script l.1150-1157) with `.plate.is-active { translate: 0 -16px }` (l.365). Plates are 18 px thick and overlap their neighbours' top faces.
- **What:** the hovered element moves itself. With the pointer within 16 px of a plate's lower edge, the lift moves the plate away, `pointerleave` fires, the plate drops back, `pointerenter` fires again, and the plate flickers. The reference forbids this: "Hover motion never moves a neighbor or takes its pointer target."
- **Fix:** put the hit target on a static, untranslated, transparent copy of each plate's outline (a `<path class="hit">` per plate, outside the translated group, `pointer-events: all`), and translate only the visual group. Or drop the lift to 6-8 px and drive it from the grid cells only (the plate reacts and the grid is the control).

### M2 · P3 · Settle timing and first paint
- **What:** 1.4 s is beyond the 500-800 ms the reference gives for a focal entrance. With expo-out, most of the travel happens in the first 300 ms and the last 1 s is sub-pixel, so it reads as about 0.5 s. It is harmless, but the long tail keeps the compositor busy behind the first paint. The `both` fill puts the plates in their offset state before the animation starts, which is correct with no JS.
- **Fix:** 0.9 s with the same curve and the same distances. Keep the 0.15 s delay so it starts after the h1 paints.

**What motion would earn its place (nothing else):**
1. **Tab switch:** a 150 ms opacity crossfade between panels. They already share one grid cell, so this is cheap and says "same frame, different recipe". It replaces today's instant swap. Under reduced motion it stays instant.
2. **Copy acknowledged:** this exists (colour plus "Copied"). Keep it. Make sure the reduced-motion path keeps the colour change: it does, since only transitions are removed.
3. **Plate ↔ cell link:** keep it, with M1 fixed. It is the only motion that explains a relationship.
4. **Video arrival:** when `data-youtube` is set, the slot is replaced by an iframe. No motion is needed.

Explicitly not: scroll reveals on sections, staggered proof cells, counting-up figures (they imply live data and invite overclaiming), and parallax on the drawing.

**Reduced motion (P3 note):** `*{transition:none!important}` turns state feedback instant rather than removing it, which is acceptable. Smooth scroll is turned off. Good.

---

## 5. Bolder (reference/bolder.md): where it is too timid

### B1 · P2 · The proof strip under-plays the central claim
- **Where:** `#results`, `.num` 38.6 px (l.263), `.band.calm` (l.177).
- **What:** the headline figures are the 7th-largest type on the page, smaller than the tab labels and the roadmap's "0.1". The section is the shortest major band at 809 px. It uses the same opening as every other section.
- **The bolder move, in the system's own vocabulary:** the WPT figure set at the figure role's top (52 px at 1440), with "/ 1,916,620" at 0.5em ink-2. The three other figures at the same size. The proof gets the `--section-lead` tempo (L2). Nothing new: no colour, no counters, no graphics beyond the existing meter. This is exactly the bolder reference's "a flat section opts out of the system's strongest moves". Here the strongest move (big Archivo numerals) is spent on tab labels and version numbers instead.

### B2 · P3 · The closing heading is the smallest h2
- **Where:** `.closing h2` clamp(1.9rem…2.7rem) = 43.2 px (l.451).
- **Fix:** use `--fs-h2` like every other section. The closing is a peak, not a footnote.

### B3 · P3 · Spec and code linked only on hover
- **Where:** `.step:hover` (l.311-312).
- **What:** the step-to-comment link is the section's argument but shows only on hover, and never on touch.
- **Fix:** in the system's vocabulary, colour the `// Step N:` token in each comment with `--ink-2` bold (or blue-ink) at rest, matching the `.n` numerals. Then the correspondence is visible in a static screenshot.

## 6. Quieter (reference/quieter.md): where it is too loud

### Q1 · P3 · The switcher is the loudest object after the h1
- **Where:** `.seg .t` 39 px, 800 weight, 118% width (l.196), plus the selected `--blue-wash` and 1.5 px blue ring (l.201).
- **What:** four large wide-bold words in boxes read as a nav bar louder than the section's own h2. Combined with T2 and D1, the panel opens with three stacked titles: tab label 39, tab description, panel h3 30.
- **Fix:** tab label at `--fs-h3`. Keep the wash and ring, which are the correct selected-state accent.

### Q2 · P2 · Category colour (= C2)
The coloured cell flood and the five-hue key. See C2.

**Quiet already, and right:** the hero (one mark, one two-tone headline, a grey lede, a hairline box), the hairline-and-square-corner box language, and the single green. Do not quiet these further.

## 7. Distill (reference/distill.md): what to remove

### D1 · P2 · The duplicated panel title
- **Where:** `#use-cli-title` "From the command line" directly under the selected tab whose `.d` reads "From the command line". The same holds for the other three panels, which add only ", over MCP/CDP".
- **Fix:** above 640 px, visually hide `.panel h3` (keep it for the `aria-labelledby` name and the no-JS view). Below 640 px, where `.seg .d` is hidden, keep it.

### D2 · P2 · The video placeholder at full size
- **Where:** `.video` 1040 px wide, 16:9 (l.165-172). The slot holds a 150 px mark, an h2, a paragraph and a dashed "coming soon" chip.
- **What:** until the video exists, the second screen is mostly an empty frame (585 px tall at 1440).
- **Fix:** keep the slot, but in the placeholder state render it at the install box's width (860) and 21:9, or as a 120 px-tall dashed row: "Overview video, in production · Crane Weekly meanwhile ↓". It returns to 1040x16:9 when `data-youtube` is set; the script already branches on it. This keeps the user's composition (a calm hero that will hold the video) without shipping a large empty box.

### D3 · P2 · The port drawing in the CLI panel
- **Where:** `figure.ports` (l.603-607).
- **What:** it shows "CDP 127.0.0.1:9222, MCP 127.0.0.1:9223/mcp" right beside the `dt Ports` row that says the same. It is the only panel with a figure, a third isometric drawing (after the mark and before the exploded view), and it uses hatching that edges back toward the retired drafting costume.
- **Fix:** remove it. If one visual for "one process, two ports" is wanted, it belongs on Get started's run section, where it came from.

### D4 · P3 · The third mark
- **Where:** `.slot-mark` (l.550-554).
- **Fix:** remove it. The header mark and the animated hero mark already sit within 1.5 screens.

### D5 · P3 · Repeated metadata
- "macOS and Linux · arm64 and x86_64" appears in the hero meta and in the closing box head. "Pre-0.1" appears in the hero box head, the footer and the roadmap intro. Keep each once per band.
- The figcaption "Overview · in production" repeats the slot's "Overview video · coming soon". Keep one.
- The parts intro "Point at a part to find it in the drawing" describes hover. On touch it should say "Tap" or be dropped (copy lens).

### D6 · P3 · The CSS surface
These are inert in this mock:
- `.panel-text .kicker-free` (l.215), which no element uses
- the `--depth`/`--order` custom properties on plates, which no rule reads
- the `.name`/`.sub` text in the exploded SVG, which is hidden with `display: none` (l.355)
- `.exploded .plate .bal` category fills, if C2 is adopted

Remove them in the final build.

**Do not remove:** the closing install band (a user decision), the per-figure "Read the run" links and dates (principle 1), the "Not in 0.1" cell and plate (principle 2), and the "Crane is slower today." line (principle 5).

---

## 8. Proposed tokens for the final build

### Type scale (roles, not values; root 16 px)

```css
:root {
  /* families: three faces, fixed jobs */
  --sans:  "Archivo", "Archivo Fallback", "Helvetica Neue", Arial, sans-serif;     /* display, UI, labels, data */
  --serif: "Source Serif 4", "Iowan Old Style", Georgia, serif;                     /* running prose only */
  --mono:  "Source Code Pro", "Source Code Pro Fallback", ui-monospace, Menlo, monospace; /* literals only */

  /* text roles */
  --fs-caps:     0.78rem;   /* 12.5  uppercase labels: sans 650, width 78%, tracking .06em */
  --fs-small:    0.875rem;  /* 14    meta, notes, method, run lines, captions, keys, table cells, list state lines */
  --fs-ui:       0.9375rem; /* 15    nav, buttons, box heads, dt, list items, episode meta, Copy */
  --fs-body-sm:  0.9375rem; /* 15    serif secondary prose (gate, approx, spec-foot) */
  --fs-body:     1.0625rem; /* 17    serif body: panel copy, section intros, spec steps */
  --fs-lede:     clamp(1.0625rem, 1rem + 0.3vw, 1.25rem);   /* 17 → 20  hero lede */
  --fs-title:    1.125rem;  /* 18    card titles: proof cell, part cell, roadmap item, small episode; sans 650-700 */
  --fs-h3:       clamp(1.375rem, 1.1rem + 0.8vw, 1.75rem); /* 22 → 28  tab labels, panel h3, latest episode, slot h2 */
  --fs-h2:       clamp(2rem, 1.3rem + 2.2vw, 3.25rem);     /* 32 → 52  every section h2, closing included */
  --fs-figure:   clamp(2rem, 1.3rem + 2.2vw, 3.25rem);     /* 32 → 52  proof figures, version numbers; never above h2 */
  --fs-figure-sm: clamp(1.5rem, 1.25rem + 0.6vw, 1.875rem);/* 24 → 30  memory/time pair */
  --fs-display:  clamp(2.6rem, 1.1rem + 5.2vw, 5.4rem);    /* 42 → 86  h1 only */

  /* code */
  --fs-code-lg:  0.9375rem; /* 15  install box (hero and closing) */
  --fs-code:     0.875rem;  /* 14  panel code, spec source, table literals */
  --fs-code-inline: 0.875em;

  /* leading */
  --lh-display: 0.96;  --lh-heading: 1.05;  --lh-title: 1.25;
  --lh-ui: 1.45;       --lh-body: 1.6;      --lh-code: 1.7;

  /* tracking and width */
  --tr-display: -0.035em; --tr-h2: -0.03em; --tr-h3: -0.02em; --tr-caps: 0.06em;
  --wd-brand: 118%; --wd-heading: 112%; --wd-ui: 100%; --wd-caps: 78%;

  /* weights (variable): 400 text, 600 UI emphasis, 650 titles/caps, 760 headings, 800 brand only */
}
```

That is 12 text roles (two share a size and differ by family) and 2 code sizes, against 49 today. Adjacent sans
steps are 12.5 / 14 / 15 / 18 / 22-28 / 32-52 / 42-86. Where two neighbouring roles are within 10% (14 vs 15, 17
vs 18), they always differ in family or weight as well as size, so each job stays distinct.

**Selector mapping (main moves):**
- `.seg .t` → `--fs-h3` at `--wd-brand`.
- `.num` and `.ms-h .ver` → `--fs-figure`.
- `.duo .num` → `--fs-figure-sm`.
- `.closing h2` and `.paths .head h2` → `--fs-h2`.
- `.method`, `.pc p`, `.drawing figcaption`, `footer p` → sans `--fs-small`.
- `.cell .note`, `.run`, `.meter-key`, `.key`, `.legend`, `.items .state`, `.done-list li`, `.later`, table cells → `--fs-small`.
- `.ep-meta`, `.box-head .what`, `.back dt`, `.more`, `.btn`, `.nav a`, `.copy` → `--fs-ui`.
- `.cell h3`, `.pc h3`, `.items .what`, `.ep h3` → `--fs-title`.
- `.ep-latest h3`, `.panel h3`, `.slot h2` → `--fs-h3`.

### Spacing scale (4 px base)

```css
:root {
  --s-1: 4px;  --s-2: 8px;  --s-3: 12px; --s-4: 16px; --s-5: 24px;
  --s-6: 32px; --s-7: 48px; --s-8: 64px; --s-9: 96px; --s-10: 128px;

  /* semantic roles */
  --gap-inline:   var(--s-2);   /* icon-label, chip internals */
  --gap-stack:    var(--s-3);   /* label → figure → note inside a cell */
  --pad-control:  var(--s-2) var(--s-3);           /* Copy, nav links, buttons (+2 px vertical on .btn) */
  --pad-box-head: var(--s-2) var(--s-2) var(--s-2) var(--s-4);
  --pad-box:      var(--s-4) var(--s-5);           /* code and install bodies */
  --pad-cell:     var(--s-5);                      /* proof, parts, roadmap cells (20 px at < 720) */
  --pad-panel:    var(--s-7) var(--s-7);           /* switcher panel; var(--s-5) var(--s-4) at < 900 */
  --head-gap:     var(--s-7);                      /* section head → content; var(--s-6) at < 720 */
  --section-lead: clamp(var(--s-8), 4rem + 4vw, var(--s-10));  /* 64 → 128  paths, proof */
  --section:      clamp(var(--s-8), 3rem + 3vw, var(--s-9));   /* 64 → 96   spec, parts, roadmap */
  --section-tight:clamp(var(--s-7), 2.5rem + 2vw, 80px);       /* 48 → 80   weekly, closing */
  --hero-top:     clamp(var(--s-7), 2rem + 4vw, var(--s-9));   /* 48 → 96 */
}
```

Snap the current values: 6/7 → 8; 9/10/11 → 12; 14/15 → 16 (or 12 in dense rows); 18/20/22/26/28 → 24 (or 16/32 by role); 30/34/36/40/44 → 32 or 48; 56 → 48 or 64; 72/80 → 64 or 96; 104/112/120 → 96 or 128.

### Layout tokens

```css
:root {
  --wrap: min(1200px, 100% - 2 * var(--gutter));   /* gutter 16 → 32 at 720 (keep) */
  --grid: repeat(12, minmax(0, 1fr)); --grid-gap: var(--s-5);
  --split-a: span 5; --split-b: span 7;             /* every two-part split: head, panel, spec, parts */
  --measure: 64ch;          /* section intros, panel copy */
  --measure-narrow: 56ch;   /* centred lede and closing copy, at most 2 lines */
  --col-install: 860px;     /* hero and closing install boxes (one width, not 860 and 780) */
  --col-media: 1040px;      /* overview video once it exists */
}
```

---

## Method and evidence

- Screenshots: `impeccable shot` at 1440x900 and 390x844, both the first viewport and the full page (`?still`). The parts hover states were rendered from a scratch copy with `is-active` set on part 9 and on part 2.
- Computed styles, measure, section heights, code overflow and contrast: a headless Chrome probe over the live page. Contrast uses WCAG relative luminance, with OKLCH converted through canvas sRGB.
- Detector: `detect --scope type` gave 16 advisory off-ramp sizes (against the stale DESIGN.md), 3 `undersized-ui-text` (false positives, see section 1) and 1 `flat-type-hierarchy` (a footer false positive). `--scope layout` was clean. The full scan added 6 `design-system-color` advisories, because DESIGN.md still holds the retired light palette. The detector caught none of T2, T3, L1, L3 or C1. Those came from rendered evidence.
- Scratch files were removed after the pass.
