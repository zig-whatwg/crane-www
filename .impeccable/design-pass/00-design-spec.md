# Crane website - formal design spec (design pass on the "Four paths" mockup)

Date: 2026-12-04. Target: `.impeccable/mocks/proto2/paths/index.html` (chosen by the user), becoming `index.html`,
plus a rewritten `get-started/index.html`. Inputs: reports 01-08 in this folder, PRODUCT.md, the Crane README and
roadmap, the 18-site research. Scores of the mockup: design 25/36 (69%, Acceptable), technical 15/20 (Good).

## 1. Goals (from 01, ranked)
G1 understand it in a minute (name, claim, install, evidence link in the first viewport) ·
G2 every claim survives checking (0 wrong, 0 undated, 0 hand-copied figures) ·
G3 leave with a working next step on one of four paths · G4 get feedback before 0.1 · G5 follow along to 0.1.
G2 is a release gate for the site itself.

## 2. Truth fixes (must land first; G2)
1. Gate claim: "0 files blocking since 22 Nov" is false (2 blocked on 26 Nov, 1 on 27 Nov). Say "0 files block the
   0.1 gate today (3 Dec 2026)" with a link to the revision history. (01 IA-01)
2. Spec section: pre-insert is DOM Standard 4.2.3, and step 1 now reads "Ensure pre-insert validity given node,
   parent, child, and « »". Quote the live text, note that Crane's comment predates the wording change, and file the
   stale "4.2.5" comment as a Crane issue. (02 F1-F2, 06)
3. Roadmap: both "in progress" 0.1 items are stale (WebMCP tools moved to 0.2 on 1 Dec; configure_webauthn shipped).
   Source open work from GitHub milestone 0.1 (65 closed, 11 open), dated. (01 IA-03)
4. MCP: one unit only on the page (cases equal, 98 / 112, as published on /mcp/ with its date); never mix 64/66
   tools, 98/112 cases and the 40/6/8/10/2 breakdown. (02 F7, 01 IA-04)
5. Frameworks figures are from 14-23 Nov runs, not 3 Dec: date them as published. (01 IA-05)
6. CDP: clicks do NOT work today (tested, 08): Playwright `click`/`fill` time out, Puppeteer `click` fails; navigation,
   `evaluate`, typing, `dispatchEvent('click')` and `fill(..., {force:true})` work. The CDP panel shows what works and
   says clicks need layout (0.2 approximate layout); agents are pointed at MCP's own click/fill, which work without
   geometry. (08)
7. Embedding: the nightly's `libcrane.a` is not self-contained (V8 and C deps undefined, tested, 08). The Zig/C panel
   leads with the Zig package (`zig fetch` + `-Dv8-dir`), names the pinned Zig 0.17.1-dev+77c319a0f0 and the V8
   15.7.112.43 prebuilt archive; C uses the same build via the `crane-c` module. File a Crane issue for a
   self-contained library or a documented link line. (06, 08)
8. Every command says `crane-nightly` (a release will be `crane`), including the CDP `executablePath`. (02 F6)
9. Figures exist in one place each, rewritten by a script (`tools/facts.py`, same marker style as tools/drawings.py),
   never hand-copied. (01 IA-06)

## 3. Information architecture (from 01 §4, adjusted)
Order (user-fixed): Hero + install (+ overview video) → Four ways to use it → Measured in public → Written from the
spec → What is inside (3x3 grid + exploded drawing) → Roadmap 0.1 → 0.2 → Crane Weekly → Closing install band → Footer.
- H1 stays "The browser, minus the pixels."; the lede names Crane; the first viewport (1440 and 390) holds the name,
  claim, install, the status line (nightly tag · pre-0.1 · macOS 13+ / Linux glibc 2.31+, arm64 / x86_64) and a
  "Measured in public ↓" link. One primary CTA (install Copy), repeated once in the closing band.
- Overview video: below the install as the hero's second beat, but compact until it exists (open question V).
- Four ways: tabs keep both the label and the audience word at every width (CLI · command line, MCP · AI agents,
  CDP · Playwright/Puppeteer, Zig/C · embed). Each panel: one line, What you need, the command(s), What you get back,
  a Get started link. Panel title no longer repeats the tab.
- Proof: four cells, one unit each, each with scope, run id, run date, "Read the run ↗"; proof figures are the most
  prominent numbers on the page (type fix below).
- Parts: drawing beside a 3x3 grid; colour only on balloons/key; the active cell takes a neutral raised fill, not its
  hue; works by focus and tap, not only hover; drawing labels hidden on phones, grid carries the names.
- Roadmap: 0.1 (gate today, milestone meter, open items by theme, done items folded) and 0.2 (approximate pixels first);
  links to both milestones.
- Weekly: latest + three, a visible play mark, inline playback, "All episodes ↗"; summaries for every episode from
  its post copy (excluding Ep 2's "faster than Chrome" line).
- Consulting: "Integrating Crane into your product? All Crane consulting goes through DockYard. Talk to DockYard →"
  at the end of the Zig/C panel, in the closing band and in the footer.
- Nav: desktop Install · Use · Results · Spec · Roadmap · Weekly · GitHub · [Get started]; below 860px a `<details>`
  Menu that works without script. Footer: Use / Evidence / Project columns as plain labels (not h2).
- Get started (rewritten from the README): Install (installer, options, PATH, macOS quarantine, by hand) → Run →
  four paths (#cli, #mcp incl. absolute-path clients, #cdp incl. limits, #zig) → Limits → Build from source →
  Report a bug; each path links back to its proof cell.

## 4. Visual system (from 05 §8; the settled look)
- Ground #16171a, raised #1d1f23, ink #e8e6e0, ink-2 #a8aab0, rules #34373c/#4f535a, link #8fb8f0, pass #79c07d.
  Engine ramp retuned (tint L≈0.34) so the V8 cell passes AA. Colour = accents only.
- Type: Archivo / Source Serif 4 / Source Code Pro, self-hosted. 12 text roles + 2 code sizes replace 49 pairs;
  hierarchy fixed so h2 > panel title > tab label and the proof figures sit at h2 scale.
- 4px spacing scale, three section paces (lead, normal, tight): the hero and Results lead; spec and parts tight.
  One 12-column grid; every two-part split on the same 5|7 line.
- Code: wrap single commands with a hanging indent; comments on their own line; no sideways scroll for commands.
- Motion: the mark's plates settle once (0.9 s); a 150 ms crossfade between tabs; plates lift without leaving the
  pointer (no flicker); reduced motion off.

## 5. Hardening and access (from 04, 06, 07)
Plates are not tab stops unless they act (role=button + name + Enter/Space) - or remove them from the tab order;
Copy announces "Copied" via a live region, fallback text is platform-aware; nav fits at 320px and 200% text (no
overflow-x: clip masking); touch targets ≥ 44px on phones; skip link correct; no-JS renders every recipe; YouTube
facade for the overview video too; blocked embed shows "Watch on YouTube ↗"; failed nightly-tag fetch keeps the
static tag; relative URLs everywhere; covers lazy with a 480w size; Source Code Pro preloaded.

## 6. Launch foundations (from 07)
404 page, favicon.ico + apple-touch + 192/512 icons, 1200x630 share image + OG/Twitter tags, canonical link,
robots.txt + sitemap.xml, README + LICENSE for the site repo, a GitHub Actions Pages workflow that publishes only an
allow-list (index.html, get-started/, 404.html, assets/, favicon*, robots.txt, sitemap.xml). Analytics: open (Q).

## 7. Build plan
1 Truth + facts script → 2 rewrite Get started → 3 build index.html from the mockup with sections 3-5 →
4 foundations + Pages workflow → 5 first-viewport and full captures at 320/390/768/1024/1440 + detector →
6 independent finish review → 7 document (DESIGN.md replaced for this world) → 8 commit; push on the user's go-ahead.

## 8. The user's answers (2026-12-04)
V Overview video: keep the large 16:9 frame as the placeholder until the user supplies the YouTube id.
  (0.2 approximate layout is what unblocks Puppeteer/Playwright clicks, once Input hit-testing is decided - issue #53.)
A Analytics: none. Instead, clear GitHub CTAs to star and fork: a header GitHub button with the live star count
  (rendered only when the API answers), a "Star Crane on GitHub" + Fork pair in the closing band, and both in the footer.
R Roadmap: open items come from the GitHub milestones 0.1 and 0.2, refreshed by tools/facts.py, dated.
M MCP: no MCP number on the home page; link to the parity report instead (the proof strip keeps WPT, frameworks and
  memory vs time; the MCP door links to /mcp/).
D Say prominently "Built in public by people and AI agents", linking AGENTS.md and the merge gates.
I Crane issues opened on milestone 0.1: #116 (libcrane.a not self-contained), #117 (pre-insert § and step 1 wording).
DockYard: routing fixed by the user; proposed wording "Integrating Crane into your product? All Crane consulting goes
  through DockYard. Talk to DockYard →" (not yet explicitly confirmed).
