{
  const root = document.documentElement, $ = (q, e = document) => [...e.querySelectorAll(q)], aside = document.querySelector("aside"), menu = document.querySelector(".menu");
  // Java or Bedrock, for the whole wiki
  const edition = ed => { root.dataset.ed = ed; try { localStorage.wlEdition = ed; } catch { } for (const b of $(".ed button")) b.setAttribute("aria-pressed", b.dataset.ed === ed); };
  edition(root.dataset.ed === "java" ? "java" : "bedrock");
  for (const b of $(".ed button")) b.onclick = () => edition(b.dataset.ed);
  menu.onclick = () => menu.setAttribute("aria-expanded", aside.classList.toggle("open"));
  // search: every typed word has to be in the name, names that start with it come first
  for (const box of $(".find")) {
    const input = box.querySelector("input"), list = box.querySelector("ul"); let at = -1;
    const mark = i => { const a = $("a", list); if (!a.length) return; at = (i + a.length) % a.length; a.forEach((x, n) => x.classList.toggle("on", n === at)); a[at].scrollIntoView({ block: "nearest" }); };
    const show = () => {
      const words = input.value.toLowerCase().split(/\s+/).filter(Boolean); at = -1; list.hidden = !words.length; if (!words.length) return;
      const hits = SEARCH.map(e => ({ e, n: e[0].toLowerCase() })).filter(q => words.every(w => (q.n + " " + q.e[3].toLowerCase()).includes(w))).sort((a, b) => b.n.startsWith(words[0]) - a.n.startsWith(words[0]) || a.n.length - b.n.length).slice(0, 9);
      list.replaceChildren(...(hits.length ? hits.map(({ e: [name, url, icon, kind] }) => {
        const li = document.createElement("li"), a = document.createElement("a"), s = document.createElement("small"); a.href = url;
        if (icon) { const i = new Image(24, 24); i.src = `img/i/${icon}.png`; i.alt = ""; i.className = "px"; a.append(i); }
        s.textContent = kind; a.append(name, s); a.onclick = () => { list.hidden = true; input.value = ""; aside.classList.remove("open"); menu.setAttribute("aria-expanded", false); }; li.append(a); return li;
      }) : [Object.assign(document.createElement("li"), { innerHTML: "<span>Nothing found</span>" })]));
      if (hits.length) mark(0);
    };
    input.oninput = input.onfocus = show;
    input.onkeydown = e => { if (e.key === "ArrowDown") mark(at + 1); else if (e.key === "ArrowUp") mark(at - 1); else if (e.key === "Enter") $("a", list)[at]?.click(); else if (e.key === "Escape") { list.hidden = true; input.blur(); } else return; e.preventDefault(); };
    box.addEventListener("focusout", e => { if (!box.contains(e.relatedTarget)) setTimeout(() => list.hidden = true, 150); });
  }
  document.addEventListener("keydown", e => { if (e.key === "/" && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) { e.preventDefault(); $(".find input").find(i => i.offsetParent)?.focus(); } });
  // guns, best first
  for (const b of $(".sort button")) b.onclick = () => { const l = document.querySelector("ul.guns"), k = b.dataset.s; l.append(...[...l.children].sort((x, y) => y.dataset[k] - x.dataset[k])); for (const o of $(".sort button")) o.setAttribute("aria-pressed", o === b); };
  // one guide at a time
  const guides = $(".guide");
  if (guides.length) {
    const box = document.querySelector(".guides"), open = move => { const id = location.hash.slice(1), g = guides.find(x => x.id === id) ?? guides[0]; for (const x of guides) x.classList.toggle("on", x === g); for (const a of $(".picks a")) a.toggleAttribute("aria-current", a.hash === "#" + g.id); if (move && g.id === id) box.scrollIntoView(); };
    box.classList.add("one"); open(true); addEventListener("hashchange", () => open(true));
  }
  // what a skill level gives
  const lvl = document.getElementById("lvl");
  if (lvl) lvl.oninput = () => {
    const n = +lvl.value, num = v => +v.toFixed(1); document.getElementById("lv").textContent = n; document.getElementById("xp").textContent = `${(50 * n + 5 * n * (n - 1)).toLocaleString("en")} XP in all`;
    for (const p of $(".perk")) { const v = num(p.dataset.r * n / 10); p.querySelector("span b").textContent = v + "%"; p.querySelector("i b").style.width = v + "%"; }
  };
  for (const b of $("[data-copy]")) b.onclick = async () => { try { await navigator.clipboard.writeText(b.closest(".code").querySelector("code").textContent); b.textContent = "Copied"; } catch { b.textContent = "Select and copy"; } setTimeout(() => b.textContent = "Copy", 1600); };
}
