"""Checks the Workbench recipes: none may look like a vanilla crafting recipe or like another of ours, and every ingredient needs a base item of its own on Java."""
import glob, json, os, sys, zipfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "../../tools/wasteland"))
import data as D
z = zipfile.ZipFile(glob.glob(os.path.join(H, "../java_26.4.1/versions/*/*.jar"))[0]); names = [n for n in z.namelist() if n.endswith(".json")]
tags = {n[25:-5]: json.loads(z.read(n))["values"] for n in names if n.startswith("data/minecraft/tags/item/")}
def items(x):
    if isinstance(x, dict): x = x.get("item") or x.get("id") or "#" + x.get("tag", "")
    if isinstance(x, list): return set().union(*map(items, x))
    return set().union(*map(items, tags.get(x.split(":")[-1].lstrip("#"), []))) if x.startswith("#") else {x.split(":")[-1]}
def base(k): return items("#minecraft:planks") if k == "planks" else {D.ITEMS[k][1]} if k in D.ITEMS else set(D.VANILLA[k][2]) if k in D.VANILLA else {k}
van = []
for n in names:
    if not n.startswith("data/minecraft/recipe/"): continue
    r = json.loads(z.read(n)); t = r["type"].split(":")[-1]
    if t == "crafting_shaped": van.append((n[22:-5], [[items(r["key"][c]) if c != " " else None for c in row] for row in r["pattern"]]))
    elif t in ("crafting_shapeless", "crafting_transmute"): van.append((n[22:-5], [items(i) for i in r.get("ingredients") or [r["input"], r["material"]]]))
G = [(r, c) for _, _, rs in D.TABS for r, n, c in rs if isinstance(c, D.Grid)]; bad = 0; seen = {}
flips = lambda rows: {tuple(rows), tuple(r[::-1] for r in rows)}
def fit(v, q): return len(v) == len(q) and len(v[0]) == len(q[0]) and all((x is None) == (y is None) and (x is None or x & y) for a, b in zip(v, q) for x, y in zip(a, b))
grid = lambda rows, key: [[base(key[c]) if c != " " else None for c in row] for row in rows]
for r, c in G:
    a = [grid(f, D.LETTERS) for f in flips(c.shape)]; flat = [x for row in a[0] for x in row if x]
    for vn, v in van + [(i, grid(s, k) if s else [base(x) for x in k]) for i, (_, _, s, k) in D.CRAFT.items()]:
        if any(fit(v, q) for q in a) if isinstance(v[0], list) else len(v) == len(flat) and all(any(x & y for y in v) for x in flat) and all(any(x & y for x in flat) for y in v): print("CLASH", r, c.shape, vn); bad += 1
    for f in flips(c.shape):
        if seen.setdefault(f, r) != r: print("CLASH", r, seen[f]); bad += 1
ing = {x for _, c in G for x in c if x in D.ITEMS}; own = [D.ITEMS[k][1] for k in ing]
if len(own) != len(set(own)) or "music_disc_5" in own: print("ingredients share a base item", sorted(own)); bad += 1
print(len(G), "recipes against", len(van), "vanilla ones:", bad or "no", "clashes"); sys.exit(bool(bad))
