# Critique Assessment B: detector + browser evidence

Target: .impeccable/mocks/proto2/paths/index.html (live http://127.0.0.1:8765/.impeccable/mocks/proto2/paths/?still)
Scanned: CLI `detect --json` on the file (exit 2, 24 findings); URL `detect --json` at 1440x900 (`[]`) and 390x844 (`[]`).
Screenshots: full-page at both viewports (read). No mutable browser tool exists in this environment: no overlay, no injection preflight, no live server started.
An empty URL result is not "clean": the detector does not judge layout.

## Counts by rule (CLI)
| Rule | Count | Verdict |
|---|---|---|
| undersized-ui-text | 3 | false positive |
| design-system-color | 5 | verified, advisory drift |
| design-system-font-size | 15 | verified, advisory drift |
| flat-type-hierarchy | 1 | partly verified (see D5) |

Verified 20 (advisory/P3), false positive 3, partly verified 1. URL scans at both viewports: 0 findings, which also contradicts the 3 undersized-text hits.

## Findings

D1 (false positive) undersized-ui-text, lines 719, 728, 739: `.num .of` ("/ 1,916,620", "/ 19,692", "/ 112"). The CLI file scan reports 8.8px = 0.55 x 16px, resolving the em against the root and missing the parent `.num` clamp (line 263, 2rem-2.45rem; `.duo .num` 1.55rem+). In the 1440 screenshot the suffix renders about 20px, clearly readable. At 390 the minimum is about 1.55rem x 0.55 = 13.6px at worst (computed, not seen in a crop; the live URL scan at 390 flagged nothing). No action required. Optional: make `.of` a rem value so static tools agree.

D2 (verified, P3) design-system-color, line 430 and computed: off-palette literals rgb(232,230,224) skip-link background, rgb(52,55,60) header border, rgb(143,184,240) "Read the installer" link, rgb(216,210,194) and rgb(169,200,243) code-token colours, rgb(121,192,125) pass green. All are visible in the screenshots and intentional (pass green on the numbers, blue link accents). Fix: either add these as named tokens to DESIGN.md (pass, link, syntax-string, syntax-keyword, hairline) or snap to existing tokens. Pass green is the one that carries meaning (every result number): document it first.

D3 (verified, P3) design-system-font-size, lines 101,116,120,170,180,187,196,216,235,277,278,333,392,417,444,451: many one-off sizes and fluid clamp() endpoints not on the DESIGN.md ramp (0.72rem, 0.82rem, 0.9rem, 1.3rem, 22px, h2 clamps with 2.0/2.2/2.4/1.9rem minimums and 3.1/3.6/2.7rem maxima, etc.). Five different h2 clamps (lines 170, 180, 187, 392, 451) is the clearest drift. Fix: collapse to 4-5 role tokens (display, h2, h3, body, caption) and reference them; update DESIGN.md before this becomes the real index.html.

D4 (verified, P3) line 417 `font-size: 22px` is the only px size among rem values; convert to rem so it follows user font settings.

D5 (partly verified, P2) flat-type-hierarchy: reports h2 13.4px, h3 16px, body 17px, step 1.19:1. The 13.4px h2 is the footer column headings (`footer h2`, line 470, 0.84rem) which are the first h2s the detector samples in the "role sizes"; the page headings (line 180/187) are 32-58px, so the hierarchy is not flat on the page itself (confirmed in screenshots). Real residue: footer h2 (13.4px) is smaller than the h3 card titles (16px) and body (17px); use h3/p styling or a non-heading element for footer labels, and keep the document outline free of three footer h2s.

## Skipped steps
- Browser overlay / live-server presentation: no mutable browser tool.
- Per-finding screenshot crops beyond the results band (D1, D2) at 1440; 390 crops not taken.
- critique-storage slug/persistence not run (read-only brief).
