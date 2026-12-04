// Enhances what the markup already says: tabs, copy buttons, the drawing's
// parts, the release target, and the newest nightly's tag. Nothing here
// renders content the HTML does not already carry.
(() => {
  "use strict";

  // Path picker: an ARIA tablist with arrow keys.
  for (const root of document.querySelectorAll("[data-tabs]")) {
    const tabs = [...root.querySelectorAll('[role="tab"]')];
    const select = (tab, focus) => {
      for (const t of tabs) {
        const on = t === tab;
        t.setAttribute("aria-selected", String(on));
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
      }
      if (focus) tab.focus();
    };
    tabs.forEach((tab, i) => {
      tab.addEventListener("click", () => select(tab, false));
      tab.addEventListener("keydown", (e) => {
        const step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
        if (step) { e.preventDefault(); select(tabs[(i + step + tabs.length) % tabs.length], true); }
        else if (e.key === "Home") { e.preventDefault(); select(tabs[0], true); }
        else if (e.key === "End") { e.preventDefault(); select(tabs[tabs.length - 1], true); }
      });
    });
  }

  // Copy buttons on every command.
  for (const block of document.querySelectorAll(".cmd")) {
    const code = block.querySelector("code");
    if (!code || !navigator.clipboard) continue;
    const button = document.createElement("button");
    button.type = "button";
    button.className = "copy";
    button.textContent = "Copy";
    button.setAttribute("aria-label", "Copy command");
    button.addEventListener("click", async () => {
      const text = code.innerText.split("\n").map((line) => line.replace(/\s+#.*$/, "")).join("\n").trim();
      try {
        await navigator.clipboard.writeText(text);
        button.textContent = "Copied";
        button.dataset.state = "done";
      } catch {
        button.textContent = "Select it";
      }
      setTimeout(() => { button.textContent = "Copy"; delete button.dataset.state; }, 1800);
    });
    block.append(button);
  }

  // The drawing: a part in the list and its plate light together.
  const plates = new Map([...document.querySelectorAll(".exploded .plate")].map((p) => [p.dataset.part, p]));
  const rows = new Map([...document.querySelectorAll(".part[data-part]")].map((r) => [r.dataset.part, r]));
  if (plates.size) {
    let pinned = null;   // hover or focus
    let scrolled = null; // the row being read
    const paint = () => {
      const active = pinned ?? scrolled;
      for (const [id, plate] of plates) plate.classList.toggle("is-active", id === active);
      for (const [id, row] of rows) row.classList.toggle("is-active", id === active);
    };
    const pin = (id) => { pinned = id; paint(); };
    const unpin = () => { pinned = null; paint(); };
    for (const [id, el] of [...plates, ...rows]) {
      el.addEventListener("pointerenter", () => pin(id));
      el.addEventListener("pointerleave", unpin);
      el.addEventListener("focusin", () => pin(id));
      el.addEventListener("focusout", unpin);
    }
    for (const [id, plate] of plates) {
      const go = () => rows.get(id)?.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "center" });
      plate.addEventListener("click", go);
      plate.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } });
    }
    // While the parts list is read beside the sticky drawing, the row nearest
    // the middle of the viewport lifts its plate.
    const wide = matchMedia("(min-width: 68.01rem)");
    const seen = new Map();
    const io = new IntersectionObserver((entries) => {
      for (const e of entries) seen.set(e.target.dataset.part, e.isIntersecting);
      const visible = [...rows.keys()].filter((id) => seen.get(id));
      scrolled = wide.matches && visible.length ? visible[0] : null;
      paint();
    }, { rootMargin: "-45% 0px -45% 0px" });
    for (const row of rows.values()) io.observe(row);
  }

  // Figures draw their leaders and dimension lines as they scroll in.
  const drawn = document.querySelectorAll("[data-draw], .dimbar");
  if (document.documentElement.classList.contains("js-draw") && "IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      for (const e of entries) if (e.isIntersecting) { e.target.classList.add("is-drawn"); io.unobserve(e.target); }
    }, { rootMargin: "0px 0px -15% 0px" });
    for (const el of drawn) io.observe(el);
  } else {
    for (const el of drawn) el.classList.add("is-drawn");
  }

  // The overview video: once a YouTube id is set on the slot, the slot plays it (privacy-enhanced embed).
  for (const slot of document.querySelectorAll(".video-slot[data-youtube]")) {
    const id = slot.dataset.youtube.trim();
    if (!/^[A-Za-z0-9_-]{11}$/.test(id)) continue;
    const frame = Object.assign(document.createElement("iframe"), {
      src: `https://www.youtube-nocookie.com/embed/${id}`,
      title: "Crane: an overview",
      loading: "lazy",
      allow: "accelerometer; encrypted-media; gyroscope; picture-in-picture",
      allowFullscreen: true,
    });
    slot.querySelector("svg")?.replaceWith(frame);
  }

  // Crane Weekly plays on the page: a click swaps the cover for the episode (privacy-enhanced embed).
  for (const link of document.querySelectorAll("a[data-play]")) {
    link.addEventListener("click", (e) => {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
      e.preventDefault();
      const id = link.dataset.play;
      const frame = Object.assign(document.createElement("iframe"), {
        src: `https://www.youtube-nocookie.com/embed/${id}?autoplay=1&rel=0`,
        title: link.querySelector(".ep-title")?.textContent || "Crane Weekly",
        allow: "accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture",
        allowFullscreen: true,
      });
      frame.className = "ep-frame";
      link.querySelector("img")?.replaceWith(frame);
      link.removeAttribute("href");
      frame.focus();
    });
  }

  // Spec steps and their lines of source light as one row.
  for (const step of document.querySelectorAll(".step")) {
    step.addEventListener("pointerenter", () => step.classList.add("is-active"));
    step.addEventListener("pointerleave", () => step.classList.remove("is-active"));
  }

  // Release target: rewrite the commands for the chosen platform.
  const targetGroup = document.querySelector("[data-targets]");
  if (targetGroup) {
    const buttons = [...targetGroup.querySelectorAll("button")];
    const slots = document.querySelectorAll("[data-target]");
    const guess = /Mac/.test(navigator.platform) ? "macos-arm64" : /Linux/.test(navigator.platform) ? (/aarch64|arm/.test(navigator.userAgent) ? "linux-arm64" : "linux-x86_64") : null;
    const choose = (value) => {
      for (const b of buttons) b.setAttribute("aria-pressed", String(b.value === value));
      for (const s of slots) s.textContent = value;
      const linux = value.startsWith("linux");
      for (const el of document.querySelectorAll("[data-os]")) el.hidden = (el.dataset.os === "linux") !== linux;
    };
    for (const b of buttons) b.addEventListener("click", () => choose(b.value));
    choose(guess && buttons.some((b) => b.value === guess) ? guess : buttons[0].value);
  }

  // The newest nightly's tag, from GitHub's API; the markup keeps the tag the
  // page was written with when the API cannot be reached.
  const tagSlots = document.querySelectorAll("[data-nightly]");
  const revisions = document.querySelector("[data-revisions]");
  const renderRevisions = (tags) => {
    if (!revisions || !tags.length) return;
    const months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
    const rows = tags.slice(0, 3).map((tag, i, all) => {
      const [, y, m, d] = /(\d{4})-(\d{2})-(\d{2})/.exec(tag);
      const tr = document.createElement("tr");
      const rev = String.fromCharCode(64 + all.length - i);
      const a = Object.assign(document.createElement("a"), { href: `https://github.com/zig-whatwg/crane/releases/tag/${tag}`, textContent: tag });
      const cells = [rev, `${Number(d)} ${months[Number(m) - 1]} ${y}`];
      for (const text of cells) tr.append(Object.assign(document.createElement("td"), { textContent: text }));
      const last = document.createElement("td"); last.append(a); tr.append(last);
      return tr;
    });
    revisions.replaceChildren(...rows);
  };
  if ((tagSlots.length || revisions) && window.fetch) {
    fetch("https://api.github.com/repos/zig-whatwg/crane/releases?per_page=20", { headers: { Accept: "application/vnd.github+json" } })
      .then((r) => (r.ok ? r.json() : []))
      .then((list) => {
        const tags = list.map((r) => r.tag_name).filter((t) => /^nightly-\d{4}-\d{2}-\d{2}$/.test(t));
        if (tags[0]) for (const s of tagSlots) s.textContent = tags[0];
        renderRevisions(tags);
      })
      .catch(() => {});
  }

  // Sheet index: mark the section being read.
  const index = document.querySelector(".sheet-index");
  if (index) {
    const links = new Map([...index.querySelectorAll('a[href^="#"]')].map((a) => [a.getAttribute("href").slice(1), a]));
    const io = new IntersectionObserver((entries) => {
      for (const e of entries) {
        if (!e.isIntersecting) continue;
        for (const a of links.values()) a.removeAttribute("aria-current");
        links.get(e.target.id)?.setAttribute("aria-current", "true");
      }
    }, { rootMargin: "-20% 0px -70% 0px" });
    for (const id of links.keys()) { const el = document.getElementById(id); if (el) io.observe(el); }
  }
})();
