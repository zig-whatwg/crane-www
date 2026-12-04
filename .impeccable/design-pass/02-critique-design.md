Method: Assessment A (design review) only, run as an isolated sub-agent. The detector was not run (per the brief); Assessment B is separate.

# Critique, Assessment A: the "Four paths" home page mockup

- Target: `.impeccable/mocks/proto2/paths/index.html` (1197 lines), live at `http://127.0.0.1:8765/.impeccable/mocks/proto2/paths/?still`
- Inspected: 1440x900, 1280x800, 768x1024 and 390x844, first viewport and full page, dark only. Full-page heights: 8469 / 8453 / 11219 / 13175 px.
- Measured against: PRODUCT.md (including the 2026-12-04 decision bullets), crane/README.md, the live DOM Standard (fetched 2026-12-04), and the source commit `9c073b85` of `src/dom/mutation.zig`.
- Date: 2026-12-04

---

## Design specificity verdict

**Mostly authored for Crane. The hero and closing band could belong to any OSS project; the middle of the page could only belong to Crane.**

- **Generic parts.** The hero (centred mark, two-line display headline, install box, video slot) and the closing install band with three buttons follow the standard dev-tool layout: Bun, Deno and Astro all ship the same structure. Two touches save it from being fully interchangeable. First, "minus the pixels." is set in the secondary ink, so the line takes something away as it is read. Second, the mark's top plate is dashed, and its settle motion is the page's single bit of animation. The four-tab switcher is also a common pattern. Its content is specific, though: the real commands, the port drawing, "What you get back", and the "Not in 0.1" row inside the CDP panel.
- **Specific parts.** The proof strip opens its comparison by admitting that Crane is slower, and every number in it carries a date and a run link. The spec-beside-code table, the exploded drawing paired with the nine-part grid, the dashed "Pixels" plate, and the 0.2 card's dashed renderer drawing ("The pixels, approximately") all come straight from Crane's identity. No other project could use them unchanged.
- **Missed opportunities.**
  - The most product-specific object in the hero is a placeholder for content that does not exist yet (F3).
  - The parts section brings in a five-hue category palette. It is the only place where the page's colour stops being restrained, and the user ruled that out (F8).
  - The spec section is where exactness has to be beyond reproach, and it carries a wrong section number and stale wording (F1, F2).

## Overall impression

The page is calm, honest and well ordered. It does what the user asked: install first, then four ways in, then proof, spec, parts, roadmap, Weekly and a closing install band. The typography (wide Archivo display type, Source Serif text, Source Code Pro code) and the hairline-box system hold the technical-drawing precision without the drafting costume.

The biggest problem sits right after the install box: an empty "coming soon" video frame is the largest object on the page. It pushes "what can I do with it" two viewports down at desktop.

The single biggest opportunity: make the slot hold real content today, and make the hero lede name the four uses. Together, those fix the "within a minute" goal in PRODUCT.md without breaking the composition the user chose.

## Design health score (Nielsen)

| # | Heuristic | Score | Key issue, and what earns the next point |
|---|---|---|---|
| 1 | Visibility of system status | 3 | Copy feedback is visual only and never announced. Next point: F12. |
| 2 | Match system / real world | 3 | Wrong spec section number and stale quoted step; project-internal terms ("Generation 242", "0.1 gate", "worklist"). Next point: F1, F2, F5, F31, F18. |
| 3 | User control and freedom | 3 | Below 860px the section nav disappears with no replacement on a 11,000-13,000px page. Next point: F11. |
| 4 | Consistency and standards | 2 | `crane` vs `crane-nightly` in the CDP panel and footer; three different MCP units. F6, F7 -> 3; F14, F26, F30 -> 4. |
| 5 | Error prevention | 3 | "launch `crane`" leads to command-not-found for a nightly user; platform minimums missing. Next point: F6, F16. |
| 6 | Recognition rather than recall | 3 | The GitHub icon has no label at phone width; the drawing and grid can't be cross-referenced below 1000px. Next point: F4, F10, F24. |
| 7 | Flexibility and efficiency | n/a | Persuade surface. Copy buttons, a keyboard tablist and `#use-*` deep links already cover what applies. |
| 8 | Aesthetic and minimalist design | 3 | The placeholder dominates the hero, five hues in parts, an empty grey cell at tablet width, and voids in proof cells and panels. F3, F8, F9 -> 4 once F19-F22 also land. |
| 9 | Error recovery | 2 | No requirements or way forward for an unsupported machine; copy fallback says "Ctrl-C" on macOS. Next point: F16, F13. |
| 10 | Help and documentation | 3 | Every path ends on Get started and every figure links to its run. Next point: F16, and Get started must be current (see notes). |
| **Total** | | **25/36** | **69%: Acceptable (just under Good)** |

Heuristic 7 is scored n/a, so the applicable maximum is 36.

## Cognitive load

The checklist gives 3 failures and 1 partial, which is moderate load.

- Single focus: **pass**. The hero has one action (copy the install).
- Chunking: **fail**. The parts grid has 9 items. The 0.1 done-list has 6. The Weekly grid has 6. The 0.2 list has 5 plus a callout.
- Grouping: **pass**. Hairline boxes and split heads group the content cleanly.
- Visual hierarchy: **partial**. The empty video frame (1040x585 at desktop) is the largest object in the hero and outweighs the install box (F3).
- One thing at a time: **pass**. The tabs disclose one path at a time.
- Minimal choices: **fail**. The desktop header shows 7 options (Install, Use, Results, Roadmap, Weekly, GitHub, Get started). The parts grid carries 18 links.
- Working memory: **fail below 1000px**. The drawing sits above the grid, so a reader has to keep the five-colour key and the plate numbers in mind while scrolling 600-900px down to the cells (F10).
- Progressive disclosure: **pass**. The tabs do this well, and without script every panel shows.

Decision points with more than 4 visible options:
- the header nav (7);
- the parts grid (9 cells, 18 links);
- the Weekly grid (6 episodes);
- the footer (11 links, but footers are expected to be dense).

## Emotional journey

1. **Hero.** Calm and confident. The settling mark, then "The browser, minus the pixels." The install box gives reassurance at the riskiest moment, a `curl | bash`: "Pre-0.1 · checked against SHA256SUMS" and "Read the installer" sit right beside it. Good.
2. **First scroll: a valley.** The largest thing on screen is "Overview video · coming soon", followed by "Overview · in production". An evaluator gets told twice that the thing isn't here.
3. **Four ways.** Engagement returns. The tabs are big, direct and keyboard-ready, and the CLI panel's port drawing is a small delight.
4. **Proof: the trust peak.** Green WPT, framework and MCP numbers, then "Crane is slower today." with the per-browser table. Admitting the weakness raises credibility.
5. **Spec beside code: a second peak** for the spec-minded. It is undercut if they click the section label and find § 4.2.5 is DocumentOrShadowRoot (F1).
6. **Parts.** A tone shift. Five category colours make this section louder than the evidence above it.
7. **Roadmap.** A long, low-energy stretch of list reading, but honest and dated.
8. **Weekly.** Warm and human: a person shipping every week.
9. **End: closing install.** Peak-end holds. The page ends on the action, with Get started as the primary button.

## What's working

1. **The proof strip is the honest, linked evidence PRODUCT.md asks for.** Every figure carries its date and a "Read the run" link. Scope sits beside the number: testharness only, and `encoding/` holds 60%. Memory and time are shown together, with "Crane is slower today." in bold and a per-browser table, so nothing implies speed. This applies Principles 1, 2 and 5 directly, and it is the page's strongest trust device.
2. **Spec beside code shows fidelity instead of claiming it.** The step-aligned rows, the hover pairing of a spec step with its source, and links to both the spec anchor and a commit-pinned source range make the lead claim (the spec-faithful engine) visible in one glance. No other headless-browser site does this.
3. **The four-path switcher puts a working next step one click from the top.** Each panel has a copyable command, a "What you get back" list, and an honest limit ("Not in 0.1: Layout..."). The tablist is ARIA-correct with Arrow, Home and End keys. `#use-mcp` deep links work. Without script, all four panels render with their tags.

## Priority issues

**[F3 · P1] The empty overview-video slot takes the hero's prime space**
- **Why it matters:** At 1440 the "coming soon" frame spans y≈770-1355, so "Four ways to use it" starts at about y≈1590, nearly two viewports down. At 768 it starts at about y≈1390. PRODUCT.md says evaluators want the shape of what Crane does "within a minute". The first thing past the install is an absence, announced twice (slot badge and figcaption).
- **Fix:** Keep the user's composition, but put real content in it until the overview exists. The latest Crane Weekly (Ep 6) can play inline in the slot, captioned "The overview video is in production. Meanwhile: this week's Crane Weekly." Alternatively, collapse the slot to a 16:5 strip with one line. When the overview lands, set `data-youtube` and remove the stand-in.
- **Suggested command:** $impeccable layout

**[F1 · P1] The spec section cites the wrong section number**
- **Where:** line 777, `.spec-tag a.label`, "DOM Standard § 4.2.5 · pre-insert".
- **Why it matters:** In the live DOM Standard, pre-insert is in § 4.2.3, Mutation algorithms. § 4.2.5 is "Mixin DocumentOrShadowRoot". The number was copied from a stale comment in Crane's own source (`mutation.zig` line 785, `/// DOM §4.2.5 - Pre-insert`). This section exists to prove exactness, and a spec-minded evaluator, the persona it serves, will check the number first.
- **Fix:** Label it "DOM Standard · 4.2.3 Mutation algorithms · pre-insert", or drop the number and keep the anchor name. Separately, the source comment in crane needs the same correction; that is upstream work, outside this repo.
- **Suggested command:** $impeccable clarify

**[F2 · P1] The quoted spec step 1 no longer matches the live text it links to**
- **Where:** line 785.
- **Why it matters:** The page quotes "Ensure pre-insertion validity of *node* into *parent* before *child*." The Living Standard now reads "Ensure pre-insert validity given *node*, *parent*, *child*, and « »." The label links to the live spec, so a reader who clicks finds different words. That undercuts the claim that "either can be checked against the other line by line".
- **Fix:** Either quote the live text verbatim and accept that Crane's comment lags, saying so in one line, or link the spec label to a dated snapshot whose wording matches the code and print that date beside it, as the proof strip does.
- **Suggested command:** $impeccable clarify

**[F4 · P1] The GitHub link has no accessible name at phone width**
- **Where:** line 111 (`.nav .gh span { display: none }` at ≤420px) and line 514 (the icon is `aria-hidden`).
- **Why it matters:** At 390 a screen reader announces just "link" in the global header. This is a WCAG 2.4.4 / 4.1.2 failure on every page that shares the header.
- **Fix:** Hide the span with the existing `.vh` class instead of `display: none`, or add `aria-label="GitHub"` to the link.
- **Suggested command:** $impeccable harden

**[F6 · P2] The CDP panel tells nightly users to launch a binary they don't have**
- **Where:** line 649, "Or launch `crane` itself as the browser executable", and footer line 1074, "Run crane".
- **Why it matters:** The installer installs only `crane-nightly`, and PRODUCT.md says the two names never share. Someone who follows the panel sets `executablePath` to `crane` and gets an ENOENT.
- **Fix:** "Or launch `crane-nightly` itself as the browser executable (`executablePath: "~/.local/bin/crane-nightly"`)." In the footer, "Run it".
- **Suggested command:** $impeccable clarify

## Persona red flags

The landing-page personas are Jordan, Riley and Casey. Sam is added because two of the defects are accessibility failures. Two project-specific personas come from PRODUCT.md's Users section.

**Jordan (first-timer)**
- The hero lede is "headless web platform engine… WHATWG and W3C specifications… on V8". It never says what Jordan would *do* with Crane. The uses (Playwright, an AI agent, embedding) first appear about 1600px down (F5, F3).
- At 390 the tabs read only "CLI / MCP / CDP / Zig/C". Their explanations are hidden (F24).
- "0 files block the 0.1 gate", "0.1 worklist" and "Generation 242" are project-internal terms that are never glossed (F31).
- The WPT meter's "8,120 not" reads as a fragment (F18).
- "Options, and what next" doesn't say where it goes (F29).

**Riley (stress tester)**
- Follows the CDP panel's "launch `crane`" with a nightly and gets command-not-found (F6).
- Sees "64 of its 66" tools, "98 / 112" cases, and "40 equal… of its 66 tools" on one page, then 106 / 120 in the README. Can't tell which is the claim (F7).
- At 768, finds a blank grey 10th cell in the parts grid (F9).
- On macOS with the clipboard blocked, is told "press Ctrl-C" (F13).
- Clicks "DOM Standard § 4.2.5" and lands in the right place, then sees that § 4.2.5 in the TOC is a different section (F1).

**Casey (mobile)**
- On a 13,175px page there is no section nav below 860px and no menu (F11).
- The CLI command comments ("# about:blank", "# open a page") are clipped off the right edge, behind an unmarked horizontal scroll (F15).
- "Point at a part to find it in the drawing" can't be done by touch, and the drawing is about 900px above the cells (F10).
- The hero's "Pre-0.1 · checked against SHA256SUMS" line is hidden at ≤560px, so the status and the checksum reassurance disappear on the phone (F17).

**Sam (screen reader and keyboard)**
- The GitHub link is nameless at ≤420px (F4).
- "Copied" is never announced, because the button's static `aria-label` overrides the label and there is no live region (F12).
- The exploded drawing's plates are clickable (`cursor: pointer`) but can't be focused. The grid links cover the same function, so this is acceptable, but the drawing is mouse-only.
- The placeholder "Crane, in one video" is an `h2` for content that doesn't exist, which clutters the heading outline (F28).

**Project persona: Priya, AI-agent builder (arrives for the MCP server)**
- *Profile:* builds agents on Claude Code or another MCP client. Wants to know whether Crane can replace chrome-devtools-mcp and how to wire it up.
- *Red flags:*
  - The MCP tab is second, which is fine, but the hero never mentions MCP. Priya can't tell from the first viewport that she is in the right place (F5).
  - She meets three MCP measures (tools 64/66, cases 98/112, a 40/6/8/10/2 breakdown) and can't tell what "parity" means for her tools (F7).
  - The panel shows the stdio setup only. The panel copy mentions HTTP with a bearer token, but there is no command for it. That is acceptable, because the "HTTP transport, tokens and flags" link covers it, as long as Get started is current.
  - The README cites 106 / 120 while the site shows 98 / 112. PRODUCT.md explains why, but the page doesn't say a newer run exists.

**Project persona: Tomás, spec-minded engineer (arrives for the evidence)**
- *Profile:* reads WHATWG specs, contributes to WPT, and judges projects by whether their claims survive a click.
- *Red flags:*
  - The spec section's "§ 4.2.5" is wrong, and the quoted step 1 doesn't match the live spec (F1, F2). This is the one place he will check, and it fails.
  - The source link is rendered "SRC/DOM/MUTATION.ZIG": the uppercase transform misstates a case-sensitive path (F14).
  - The code column's hanging indent shifts code lines 2ch right of their comments, which is not how the source is laid out (F23).
  - "Generation 242" isn't explained, but at least it links to the run.

## Minor observations

- The proof cells have equal height, so cells 1-3 carry about 150px of dead space at 1440 under the tall Memory table (F19).
- The CLI panel carries about 120px of dead space because the panels share the tallest panel's height (F20).
- The single "A" detail tag and dashed ring on the exploded drawing are drafting notation the user asked to drop (F21).
- At ≥1000px the drawing runs about 250px past the end of the grid (F22).
- The roadmap legend comes after the box (F25).
- Weekly episodes 3, 2 and 1 have no summary, while 6, 5 and 4 do (F26).
- The Weekly covers are the user's own assets, but they bring back "SHEET 06 · WEEKLY PROGRESS REPORT" and a literal pixel crane, and Ep 1's cover is a bright blue and yellow band unlike the rest (F27).
- The closing "Read the results" button goes off-site without the external icon used elsewhere (F30).

## Questions to consider

- What if the hero lede were the routing sentence: "Drive it from Playwright, give it to an agent over MCP, or link it into Zig or C"? Then the tabs would only confirm a choice the reader has already made.
- Should the overview slot shrink to nothing until the video exists? The user asked for a calm hero that *will* hold the video, and an empty 16:9 frame is not calm, just vacant.
- Does the parts grid need colour at all? The numbers already tie each cell to its plate. One accent on hover would keep the exploded drawing precise without turning it into a legend exercise.
- The grid opens on the part Crane doesn't have ("1 Pixels, Not in 0.1"). That is honest, but is it the right first word for that section? Would numbering bottom-up (V8 = 1, Pixels = 9) keep the honesty and lead with substance?
- Should the spec example be pinned to a dated spec snapshot, the way the figures are pinned to dated runs? "Prove, don't claim" applies to quotations too.
- Should Crane Weekly move above the roadmap? The roadmap is the lowest-energy part of the page, and the videos are the most human.

---

## All findings

Ranked by impact. Line numbers refer to `.impeccable/mocks/proto2/paths/index.html`.

| ID | P | H | Where | What | Fix |
|---|---|---|---|---|---|
| F1 | P1 | 2 | l.777 `.spec-tag a.label` | "DOM Standard § 4.2.5 · pre-insert": pre-insert is in § 4.2.3 Mutation algorithms; § 4.2.5 is DocumentOrShadowRoot. Copied from a stale comment in crane's `mutation.zig:785`. | Label "§ 4.2.3 Mutation algorithms · pre-insert", or drop the number. Fix the crane source comment upstream. |
| F2 | P1 | 2 | l.785 `.s-spec` step 1 | The quoted step 1 ("Ensure pre-insertion validity of node into parent before child") differs from the live spec ("Ensure pre-insert validity given node, parent, child, and « »"), which the label links to. | Quote the live text verbatim, or link to a dated spec snapshot that matches and print its date. |
| F3 | P1 | 8 | l.547-561 `.video` | The empty "coming soon" frame is the largest hero object and pushes the four paths to y≈1590 (1440) and y≈1390 (768); the absence is announced twice. | Until the overview exists, play the latest Weekly inline in the slot with an "overview in production" caption, or collapse to a short strip. |
| F4 | P1 | 6 | l.111 `.nav .gh span{display:none}`, l.514 | The GitHub link has no accessible name at ≤420px (icon is aria-hidden). | Use `.vh` instead of `display:none`, or `aria-label="GitHub"`. |
| F5 | P2 | 2 | l.531 `.lede` | The hero says what Crane is but not what it is for. The four uses appear only in section 2. | Add one clause: "Drive it from Playwright or Puppeteer, hand it to an AI agent over MCP, or embed it in Zig or C." |
| F6 | P2 | 5 | l.649 (CDP panel), l.1074 (footer) | "launch `crane` itself" and "Run crane": a nightly installs only `crane-nightly`, so `executablePath: crane` fails. | "launch `crane-nightly`… (`executablePath: ~/.local/bin/crane-nightly`)"; footer "Run it". |
| F7 | P2 | 4 | l.619-620, l.739-741, l.965 | MCP is measured three ways on one page (64/66 tools, 98/112 cases, 40/6/8/10/2 of 66 tools), and the README shows 106/120. | Proof uses cases only; panel and roadmap use "tools built in"; the breakdown moves to the results page or a labelled small key. Optionally note "a newer run is on its way". |
| F8 | P2 | 8 | l.40-44, `.pc .b` l.333, `.key` l.323-326, plate `.is-active` | Five categorical hues (magenta, amber, teal, blue, grey) make parts the loudest section, against "small accents only". Amber can read as a warning beside the results site's semantic colours. | Neutral numbered balloons (ink outline); a single blue accent for the active plate and cell; drop the colour key or make it text. |
| F9 | P2 | 8 | l.328-330 `.pgrid` at 640-999px | Nine cells in two columns leave a 10th empty cell painted `--rule` grey (visible at 768). | `.pc.absent{grid-column:1/-1}` at 2 columns, or paint the grid background `--paper` and border the cells instead. |
| F10 | P2 | 6 | l.822 copy, l.317-320, l.380-383 | "Point at a part to find it in the drawing" fails on touch and below 1000px, where the drawing sits 600-900px above the cells. | Below 1000px change the copy (drop "Point at…"), skip the hover link, and let the numbers carry the mapping. Keep the side-by-side layout for ≥1000px. |
| F11 | P2 | 3 | l.110 `.nav .wide{display:none}` | Below 860px the section links vanish with no menu on an 11-13k px page. | A `<details>` "Sections" disclosure (works without JS), or a scrollable secondary row under the header. |
| F12 | P2 | 1 | `.copy` buttons l.537, 598, 628…, script l.1086-1099 | A static `aria-label` hides the "Copied" / "Selected" status from screen readers, and there is no live region. | Add one visually hidden `aria-live="polite"` region and write the status into it. Drop `aria-label` and use visible text plus `.vh` context. |
| F13 | P3 | 9 | l.1096 | The copy fallback says "press Ctrl-C" on macOS too. | Detect the platform: "press ⌘C" or "press Ctrl-C". |
| F14 | P2 | 4 | l.778 `.spec-tag a.label` + `.label` l.91 | The uppercase transform renders the case-sensitive path as "SRC/DOM/MUTATION.ZIG" in the exactness section. | Give the source link mono type in its original case, without `.label`. |
| F15 | P2 | 8 | l.159 `.code pre`, CLI block l.599-601 at 390 | The aligned `# comments` are clipped off-screen behind an unmarked horizontal scroll. | At <560px put each comment on its own line above its command, or `white-space: pre-wrap` this block. |
| F16 | P2 | 9 | l.542 `.hero-meta`, l.1053 | No platform minimums (macOS 13+, glibc 2.31+) and no word about Windows next to a `curl \| bash`, so an unsupported machine fails with no hint. | "macOS 13+ and Linux (glibc 2.31+) · arm64 and x86_64", plus a link to the installer's `--list` or the Releases page. |
| F17 | P3 | 1 | l.483 `.box-head .plat{display:none}` ≤560px | On phones the hero loses "Pre-0.1 · checked against SHA256SUMS". | Keep a short version ("Pre-0.1 · SHA-256 checked") or move it under the box. |
| F18 | P3 | 2 | l.721-722 `.meter` | The 99.58% bar renders visually full, so the remainder is invisible; "8,120 not" is a fragment. | Drop the meter, or key it "8,120 failing, timed out or not run". |
| F19 | P3 | 8 | l.261, l.288 `.cell`, `.run{margin-top:auto}` | About 150px of void in proof cells 1-3 at ≥1120px, caused by the tall Memory table. | Move the per-browser table into a `<details>` or a full-width row below, or let the cells end ragged. |
| F20 | P3 | 8 | l.213 `.js .panel[hidden]{visibility:hidden}` | All panels take the tallest panel's height, leaving about 120px empty under CLI. | Accept it for stability, or lay out the CLI panel's port drawing to fill the right column. |
| F21 | P3 | 8 | l.893 `.detail-ref` "A" | A lone drafting detail tag and dashed ring: drafting costume the user asked to drop. | Remove the letter tag; keep a plain ring linked with a text label ("pre-insert, above") or remove both. |
| F22 | P3 | 8 | l.318-321 `.drawing` ≥1000px | The drawing runs about 250px below the end of the grid, leaving dead space. | Cap `max-height` near the grid height (~540px) or narrow the column to 3fr. |
| F23 | P3 | 2 | l.307 `.s-src` text-indent | The hanging indent shifts code lines 2ch right of their comments, misrepresenting the source layout. | Remove the hanging indent; wrap without indent, or scroll. |
| F24 | P3 | 6 | l.236 `.seg .d,.seg .p{display:none}` ≤640px | Mobile tabs are bare acronyms. | Keep `.d` as a small second line ("AI agent", "Playwright", "Embed", "Command line"). |
| F25 | P3 | 6 | l.996 `.legend` | The status legend comes after the lists it decodes. | Move it into the section head or the top of the box. |
| F26 | P3 | 4 | l.1026-1040 | Episodes 3, 2 and 1 lack the one-line summary that 6, 5 and 4 have. | One sentence each, or drop summaries from the small cards. |
| F27 | P3 | 8 | Weekly covers (user assets) | "SHEET 06 · WEEKLY PROGRESS REPORT" and a pixel construction crane revive the costume and metaphor the user rejected; Ep 1's blue and yellow cover breaks the set. | The user's call: keep, or use site-made neutral posters (title + date) and let the covers play inside the player. |
| F28 | P3 | 8 | l.555, l.557, l.560 | The placeholder uses an `h2` for absent content, and "coming soon" / "in production" says the same thing twice. | Use a `<p>` for the slot title; say it once. |
| F29 | P3 | 2 | l.544 | "Options, and what next" is vague link text. | "Installer options and first run". |
| F30 | P3 | 4 | l.1060 | The off-site "Read the results" button lacks the external icon used elsewhere. | Add `.ext` or the icon. |
| F31 | P3 | 2 | l.720, l.724, l.963 | "0.1 worklist", "block the 0.1 gate" and "Generation 242" are never glossed. | "0 files block the 0.1 release (the WPT files 0.1 must pass)"; "Run 242". |

31 findings: 4 P1, 11 P2, 16 P3.

## Run notes

- **Independence:** this was Assessment A alone, in an isolated sub-agent. It saw no detector output, and the detector was not run (per the brief).
- **Browser:** screenshots came from `impeccable shot` (first viewport and `--full`) at the four viewports with `?still`. The full pages were sliced for reading. The live page was served by the existing static server on :8765, which this run did not start.
- **Fact checks:**
  - The DOM Standard was fetched live on 2026-12-04, confirming § 4.2.3 and the current step-1 wording.
  - `git show 9c073b85:src/dom/mutation.zig` confirmed that the code and comments quoted on the page match the source and that the § 4.2.5 error originates there.
  - README confirmed: `crane-nightly` naming, `executablePath`, 106/120, `-Dv8-dir`, `ran 42`.
- **Out of scope but load-bearing:** the four panel links, the header CTA and the closing primary button all go to `/get-started/`, which dp-common.md calls stale. The page's promise ("each ends on Get started") depends on that page being brought up to date before this one ships.
- **Scratch:** screenshots and slices in `.impeccable/tmp/crit-a/` were deleted at the end of the run.
