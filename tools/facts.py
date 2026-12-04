"""Writes Crane's published figures into the pages, each with its date and its source.

    python3 tools/facts.py            # fetch, then rewrite the marked regions
    python3 tools/facts.py --dry-run  # fetch, then print the diff; write nothing

A figure lives in the pages between <!--fact:NAME--> and <!--/fact:NAME-->, once per page, and nowhere else: the
results site (https://zig-whatwg.github.io/crane/) and the GitHub API are the only sources, and this script is the
only writer. It never invents a value: when a source cannot be fetched, or does not say what this script expects
(a figure, its date, a run id), the region keeps what it had and the script says so and exits 1.

Python 3 standard library only. Set GITHUB_TOKEN (or GH_TOKEN) to lift the API's 60-requests-an-hour limit.
"""
import argparse
import datetime
import difflib
import functools
import html as htmllib
import json
import os
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["index.html", "get-started/index.html"]
RESULTS = "https://zig-whatwg.github.io/crane/"
REPO = "https://github.com/zig-whatwg/crane"
API = "https://api.github.com/repos/zig-whatwg/crane"
TODAY = datetime.date.today()

# Milestone 0.2 items the home page names, in this order (approximate geometry, #53, has its own box).
SELECTED_02 = [47, 55, 54, 46, 38, 45]
# Open issues are grouped by their first matching label.
THEMES = [
    ("Bugs", {"bug"}),
    ("Conformance", {"conformance"}),
    ("Tooling and build", {"tooling", "build", "refactor", "wpt-runner"}),
    ("Docs", {"docs"}),
]


class FactError(Exception):
    """A source did not give a value this script can vouch for."""


# ------------------------------------------------------------------ helpers

def num(s):
    return int(s.replace(",", ""))


def fmt(n):
    return f"{n:,}"


def short(d):
    return f"{d.day} {d:%b %Y}"


def long(d):
    return f"{d.day} {d:%B %Y}"


def time(d, text=None):
    return f'<time datetime="{d.isoformat()}">{text or short(d)}</time>'


def times(percent):
    """A percentage of a browser's time as 'n times', to the nearest half: 196 -> '2', 350 -> '3.5'."""
    x = round(percent / 100 * 2) / 2
    return f"{x:g}"


def esc(s):
    return htmllib.escape(s, quote=True)


def text_of(html):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", html, flags=re.S)
    t = re.sub(r"<[^>]+>", "", t)
    return re.sub(r"\s+", " ", htmllib.unescape(t))


def need(pattern, s, what, flags=0):
    m = re.search(pattern, s, flags)
    if not m:
        raise FactError(f"no {what} found")
    return m


def iso(s):
    return datetime.date.fromisoformat(s[:10])


# ------------------------------------------------------------------ sources

def fetch(url, accept=None):
    req = urllib.request.Request(url, headers={"User-Agent": "crane-www-facts"})
    if accept:
        req.add_header("Accept", accept)
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read().decode("utf-8")
    except Exception as e:  # network, HTTP status, decoding: all mean "no value"
        raise FactError(f"could not fetch {url}: {e}") from None


@functools.lru_cache(None)
def page(path):
    return fetch(RESULTS + path)


@functools.lru_cache(None)
def api(path):
    return fetch(API + path, "application/vnd.github+json")


# ------------------------------------------------------------------ parsers

def parse_wpt(html):
    m = need(r'<span class="hl-pass">([\d,]+)</span><span class="hl-of">\s*/\s*([\d,]+)</span>', html, "WPT headline")
    d = {"pass": num(m[1]), "total": num(m[2])}
    d["files"] = num(need(r"<dt>Test files</dt><dd>([\d,]+)</dd>", html, "test-file count")[1])
    d["blocking"] = num(need(r"<dt>Blocking files</dt><dd>([\d,]+)</dd>", html, "blocking count")[1])
    d["generation"] = int(need(r"This version</dt><dd>Generation (\d+)", html, "generation")[1])
    when = need(r"last updated (\d{1,2} [A-Z][a-z]+ \d{4})", html, "page date")[1]
    d["date"] = datetime.datetime.strptime(when, "%d %B %Y").date()

    text = text_of(html)
    m = need(r"([\d,]+) testharness files and ([\d,]+) crashtests", text, "worklist split")
    d["testharness"], d["crashtests"] = num(m[1]), num(m[2])
    d["suites"] = int(need(r"in (\d+) suites", text, "suite count")[1])
    d["encoding_share"] = int(need(r"encoding/\s*,?\s*which holds (\d+)% of all reported subtests", text, "encoding/ share")[1])
    exempt = [num(x) for x in re.findall(r"([\d,]+) files? that would block", text)]
    if not exempt:
        raise FactError("no exempt-file counts found")
    d["exempt"] = sum(exempt)
    d["renderer"] = num(need(r"([\d,]+) files? that would block,? (?:are )?exempt until a renderer answers geometry",
                             text, "needs-renderer count")[1])

    rows = [(int(n), iso(at), int(b)) for n, at, b in
            re.findall(r'<tr data-n="(\d+)" data-at="([\d-]+)T[^"]*"[^>]*?data-blocking="(\d+)"', html)]
    if not rows:
        raise FactError("no revision history found")
    rows.sort(reverse=True)
    if rows[0][0] != d["generation"] or rows[0][2] != d["blocking"]:
        raise FactError("the revision history disagrees with the headline")
    zeros = [r for r in rows if r[2] == 0]
    d["first_zero"] = (zeros[-1][0], zeros[-1][1]) if zeros else None
    d["zero_since"] = None
    for r in rows:
        if r[2] != 0:
            break
        d["zero_since"] = (r[0], r[1])
    return d


def parse_frameworks(html):
    m = need(r'<p class="headline-figure">([\d,]+)<span class="hl-of">\s*/\s*([\d,]+)</span>', html, "frameworks headline")
    d = {"pass": num(m[1]), "total": num(m[2])}
    m = need(r"Chrome <b>([\d,]+)</b>\s*/\s*([\d,]+) passing", html, "Chrome's figure")
    d["chrome_pass"], d["chrome_total"] = num(m[1]), num(m[2])
    dates = sorted(iso(x) for x in re.findall(r"own runner on (\d{4}-\d{2}-\d{2})", html))
    if not dates:
        raise FactError("no run dates found")
    d["first"], d["last"] = dates[0], dates[-1]
    names = []
    for n in re.findall(r'<span class="fr-title">([^<]+)</span>', html):
        n = htmllib.unescape(n).strip()
        if n != "TodoMVC" and n not in names:
            names.append(n)
    if not names:
        raise FactError("no framework names found")
    d["names"] = names
    return d


def parse_performance(html):
    rnd = int(need(r'<p class="subtitle">Round (\d+):', html, "round")[1])
    d = {"round": rnd}
    d["date"] = iso(need(rf"Round {rnd}, (\d{{4}}-\d{{2}}-\d{{2}}), Crane", html, f"round {rnd}'s date")[1])
    d["machine"] = need(r"Measured on ([^,<]+),", html, "machine")[1].strip()
    table = need(r'class="listing versus".*?</table>', html, "browser table", re.S)[0]
    rows = re.findall(r'<tr><th scope="row">([^<]+)</th><td data-label="Version">([^<]+)</td>'
                      r'<td class="n[^"]*" data-label="Time">(\d+)%</td><td class="n" data-label="Time, workloads">(\d+)</td>'
                      r'<td class="n[^"]*" data-label="Memory">(\d+)%</td><td class="n" data-label="Memory, workloads">(\d+)</td></tr>',
                      table)
    if not rows:
        raise FactError("no browser rows found")
    d["rows"] = [(b, v, int(t), int(m)) for b, v, t, _tw, m, _mw in rows]
    ts = [r[2] for r in d["rows"]]
    ms = [r[3] for r in d["rows"]]
    ws = [int(r[3]) for r in rows] + [int(r[5]) for r in rows]
    d["time"], d["memory"], d["workloads"] = (min(ts), max(ts)), (min(ms), max(ms)), (min(ws), max(ws))
    return d


def parse_nightlies(text):
    tags = [(r["tag_name"], iso(r["published_at"])) for r in json.loads(text)
            if r.get("tag_name", "").startswith("nightly-") and r.get("published_at")]
    if not tags:
        raise FactError("no nightly releases found")
    return sorted(tags, key=lambda t: t[1], reverse=True)


def parse_milestone(text, title):
    for m in json.loads(text):
        if m.get("title") == title:
            return {"number": m["number"], "title": title, "open": m["open_issues"], "closed": m["closed_issues"],
                    "url": m["html_url"]}
    raise FactError(f"no milestone {title}")


def parse_issues(text):
    return [{"number": i["number"], "title": i["title"], "url": i["html_url"],
             "labels": [label["name"] for label in i.get("labels", [])]}
            for i in json.loads(text) if "pull_request" not in i]


def group_issues(issues):
    groups = {name: [] for name, _ in THEMES}
    groups["Other"] = []
    for i in issues:
        for name, labels in THEMES:
            if labels & set(i["labels"]):
                groups[name].append(i)
                break
        else:
            groups["Other"].append(i)
    return [(name, items) for name, items in groups.items() if items]


# ------------------------------------------------------------------ renderers

EXT = '<svg class="icon" aria-hidden="true"><use href="#i-ext"/></svg>'


def render_wpt(d):
    files = "file" if d["blocking"] == 1 else "files"
    gate = f'<b>{fmt(d["blocking"])} {files}</b> block the 0.1 gate.'
    if d["blocking"] == 0 and d["first_zero"]:
        g, when = d["first_zero"]
        since = d["zero_since"]
        gate += f' The count first reached 0 in generation {g} ({time(when)})'
        gate += f' and has held since generation {since[0]} ({time(since[1])}).' if since and since[0] != g else "."
    return f'''
        <p class="num pass">{fmt(d["pass"])} <span class="of">/ {fmt(d["total"])}</span></p>
        <p class="note">subtests passing, over the {fmt(d["files"])} files of the 0.1 worklist ({fmt(d["testharness"])} testharness files and {fmt(d["crashtests"])} crashtests) in {d["suites"]} suites.</p>
        <p class="note">{gate} <a href="{RESULTS}#history">Every generation</a>.</p>
        <p class="method">A file blocks when it crashes, errors, times out or passes no subtest; {fmt(d["exempt"])} that would are exempt, <a href="{RESULTS}#status">each with its evidence</a>. Reftests and tests that need layout are out of scope, and <code>encoding/</code> holds {d["encoding_share"]}% of the subtests.</p>
        <p class="run"><span>Generation {d["generation"]} · {time(d["date"])}</span><a class="ext" href="{RESULTS}">WPT results{EXT}</a></p>
        '''


def render_frameworks(d):
    names = ", ".join(sorted(d["names"], key=str.lower))
    more = d["chrome_total"] - d["total"]
    span = time(d["first"], f"{d['first'].day} {d['first']:%b}") if d["first"].year == d["last"].year else time(d["first"])
    when = f'{span}–{time(d["last"])}' if d["first"] != d["last"] else time(d["last"])
    return f'''
        <p class="num pass">{fmt(d["pass"])} <span class="of">/ {fmt(d["total"])}</span></p>
        <p class="note">of the frameworks' own tests pass in Crane, run by each project's own runner.</p>
        <dl class="vs">
          <div><dt>Crane</dt><dd>{fmt(d["pass"])} / {fmt(d["total"])}</dd></div>
          <div><dt>Chrome</dt><dd>{fmt(d["chrome_pass"])} / {fmt(d["chrome_total"])}</dd></div>
        </dl>
        <p class="method">{names}. Chrome runs {fmt(more)} more tests: <a href="{RESULTS}frameworks/#not-run">those Crane does not run, with the reason for each</a>.</p>
        <p class="run"><span>Runs of {when}</span><a class="ext" href="{RESULTS}frameworks/">Frameworks results{EXT}</a></p>
        '''


def render_perf(d):
    rows = "\n".join(f'            <tr><th scope="row">{esc(b)}</th><td>{m}%</td><td>{t}%</td></tr>'
                     for b, _v, t, m in d["rows"])
    (t0, t1), (m0, m1), (w0, w1) = d["time"], d["memory"], d["workloads"]
    return f'''
        <div class="duo">
          <div><p class="num">{m0}–{m1}%</p><p class="lbl">of the memory each browser uses</p></div>
          <div><p class="num">{t0}–{t1}%</p><p class="lbl">of the time each browser takes</p></div>
        </div>
        <p class="slower">Crane is slower: about {times(t0)} to {times(t1)} times each browser's time.</p>
        <table class="br">
          <thead><tr><th scope="col">Browser</th><th scope="col">Memory</th><th scope="col">Time</th></tr></thead>
          <tbody>
{rows}
          </tbody>
        </table>
        <p class="method">Geometric means over {w0} to {w1} workloads, one {esc(d["machine"])}, pinned browser versions, Crane's ReleaseSafe build.</p>
        <p class="run"><span>Round {d["round"]} · {time(d["date"])}</span><a class="ext" href="{RESULTS}performance/">Performance, round {d["round"]}{EXT}</a></p>
        '''


def render_renderer(d):
    return (f'<a href="{RESULTS}#exempt-needs-renderer">{fmt(d["renderer"])} WPT files</a> wait on it '
            f'(generation {d["generation"]}, {time(d["date"])})')


def render_nightly(tags):
    tag, _when = tags[0]
    return f'<a href="{REPO}/releases" data-nightly>{esc(tag)}</a>'


def render_nightlies(tags):
    items = "\n".join(f'          <li><code>{esc(t)}</code><span>published {time(w)}</span></li>' for t, w in tags)
    return f'''
        <ul class="nightlies">
{items}
        </ul>
        '''


def issue_item(i, doing_label="in-progress"):
    doing = doing_label in i["labels"]
    state = '<span class="vh">In progress: </span>' if doing else ""
    return (f'<li class="{"st-doing" if doing else "st-todo"}"><span class="st" aria-hidden="true"></span>'
            f'<span class="what">{state}<a href="{esc(i["url"])}">{esc(i["title"])}</a> <span class="no">#{i["number"]}</span></span></li>')


def render_m01(ms, issues, today):
    total = ms["open"] + ms["closed"]
    share = 100 * ms["closed"] / total if total else 0
    groups = []
    for name, items in group_issues(issues):
        lis = "\n".join(f"            {issue_item(i)}" for i in items)
        groups.append(f'''          <h4 class="label">{name} · {len(items)}</h4>
          <ul class="items">
{lis}
          </ul>''')
    body = "\n".join(groups)
    return f'''
        <p class="ms-count"><b>{ms["closed"]}</b> of {total} issues closed <span>in milestone {ms["title"]}, {time(today)}</span></p>
        <div class="bar" role="img" aria-label="{ms["closed"]} of {total} issues closed"><span style="width: {share:.1f}%"></span></div>
        <div class="open">
{body}
        </div>
        <p class="ms-link"><a class="ext" href="{ms["url"]}">Milestone {ms["title"]}: {ms["open"]} open{EXT}</a></p>
        '''


def render_m02(ms, issues, today):
    by_number = {i["number"]: i for i in issues}
    chosen = [by_number[n] for n in SELECTED_02 if n in by_number]
    if not chosen:
        raise FactError("none of the selected 0.2 issues is open in the milestone")
    lis = "\n".join(f"          {issue_item(i)}" for i in chosen)
    return f'''
        <p class="ms-count">Selected from <b>{ms["open"]}</b> open issues <span>in milestone {ms["title"]}, {time(today)}</span></p>
        <ul class="items">
{lis}
        </ul>
        <p class="ms-link"><a class="ext" href="{ms["url"]}">Milestone {ms["title"]}: all {ms["open"]} open{EXT}</a></p>
        '''


# ------------------------------------------------------------------ the facts

def wpt():
    return parse_wpt(page(""))


def frameworks():
    return parse_frameworks(page("frameworks/"))


def perf():
    return parse_performance(page("performance/"))


def nightlies():
    return parse_nightlies(api("/releases?per_page=30"))


def milestone(title):
    ms = parse_milestone(api("/milestones?state=all"), title)
    issues = parse_issues(api(f"/issues?milestone={ms['number']}&state=open&per_page=100"))
    if len(issues) != ms["open"]:
        raise FactError(f"milestone {title} counts {ms['open']} open issues, the list has {len(issues)}")
    return ms, issues


def read_date():
    # Only claim a fresh copy when every figure it introduces was fetched.
    wpt(), frameworks(), perf()
    return time(TODAY, long(TODAY))


FACTS = {
    "wpt": lambda: render_wpt(wpt()),
    "frameworks": lambda: render_frameworks(frameworks()),
    "perf": lambda: render_perf(perf()),
    "renderer": lambda: render_renderer(wpt()),
    "read": read_date,
    "nightly": lambda: render_nightly(nightlies()),
    "nightlies": lambda: render_nightlies(nightlies()),
    "m01": lambda: render_m01(*milestone("0.1"), TODAY),
    "m02": lambda: render_m02(*milestone("0.2"), TODAY),
}


# ------------------------------------------------------------------ rewriting

MARK = re.compile(r"<!--fact:([a-z0-9-]+)-->(.*?)<!--/fact:\1-->", re.S)


def names_in(html):
    names = [m[1] for m in MARK.finditer(html)]
    dupes = sorted({n for n in names if names.count(n) > 1})
    if dupes:
        raise FactError(f"a fact appears twice on one page: {', '.join(dupes)}")
    return names


def replace_region(html, name, content):
    pattern = re.compile(rf"<!--fact:{re.escape(name)}-->.*?<!--/fact:{re.escape(name)}-->", re.S)
    return pattern.sub(lambda _m: f"<!--fact:{name}-->{content}<!--/fact:{name}-->", html, count=1)


def apply(html, facts):
    """Rewrites every marked region it can; a region whose fact fails keeps its content. Returns (html, report)."""
    report = {}
    for name in names_in(html):
        if name not in facts:
            report[name] = "kept: no such fact in tools/facts.py"
            continue
        try:
            content = facts[name]()
        except Exception as e:  # never write a value this script could not vouch for
            report[name] = f"kept: {e}"
            continue
        new = replace_region(html, name, content)
        report[name] = "unchanged" if new == html else "updated"
        html = new
    return html, report


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--dry-run", action="store_true", help="print the diff and write nothing")
    args = ap.parse_args(argv)
    failed = False
    for rel in PAGES:
        path = ROOT / rel
        old = path.read_text()
        try:
            new, report = apply(old, FACTS)
        except FactError as e:
            print(f"{rel}: {e}", file=sys.stderr)
            failed = True
            continue
        for name, what in report.items():
            print(f"{rel}: {name}: {what}", file=sys.stderr if what.startswith("kept") else sys.stdout)
            failed |= what.startswith("kept")
        if new == old:
            continue
        if args.dry_run:
            sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), new.splitlines(True), f"a/{rel}", f"b/{rel}"))
        else:
            path.write_text(new)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
