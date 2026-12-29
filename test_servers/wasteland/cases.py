"""Writes cases.txt: what the packs should do, taken from tools/wasteland/data.py."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/wasteland"))
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): import build_java as B
from data import *
o = [f"arg\t{k}\t{B.arg(k)}" for k in [*ITEMS, *GUNS, *DEVICES, *CARS, *BENCHES]]
o += [f"station\t{k}\t{b['name']}\t{','.join(b['tabs'])}" for k, b in BENCHES.items()]
sub = lambda k: {"planks": "oak_planks", "copper": "copper_ingot"}.get(k, k)
o.append("arg\tcopper\tminecraft:copper_ingot")
for r, n, shape, i in CRAFT.values():
    if shape: g = [sub(i[c]) if c != " " else "-" for row in shape for c in row]; w, h = len(shape[0]), len(shape)
    else: g = [sub(x) for x in i]; w, h = (3, 2) if len(g) > 4 else (2, 1); g += ["-"] * (w * h - len(g))
    o.append(f"table\t{r}\t{n}\t{w}\t{h}\t{','.join(g)}")
o += [f"smelt\t{a}\t{b[0]}\t{'smoker' if a in FOOD else 'blast_furnace'}" for a, b in SMELT.items()] + [f"arg\t{a}\t{VANILLA[a][1]}" for a in FOOD]
o += [f"{'chem' if TABS[t][0] == CHEM else 'bench'}\t{i}\t{r}\t{n}\t{','.join(f'{k}:{v}' for k, v in c.items())}" for i, (t, r, n, c) in enumerate(RECIPES)]
o += [f"drop\t{m}\t" + "\t".join(map(str, d)) for m, d in DROPS.items()]
o += [f"car\t{k}\t" + ",".join(f"{a}:{d[a]}" for a in ("hp", "max", "can", "cans", "ram", "climb", "stall") if a in d) + f",seats:{len(d['seats'])},trunks:{len(d['trunks'])}" for k, d in CARS.items()]
import people
sells = [(k, *q) for k, t in people.TRADERS.items() for q in t["sells"]]
o += [f"trade\t{k}\t{200 + i}\t{q}\t{n}\t{p}" for i, (k, q, n, p) in enumerate(sells)] + [f"sell\t{301 + i}\t{q}\t{n}\t{p}" for i, (q, n, p) in enumerate(people.BUYS)]
import benchui as U
o += [f"grid\t{i}\t{r}\t{n}\t{','.join(LETTERS[q] if q != ' ' else '-' for row in [*c.shape, *['   '] * (3 - len(c.shape))] for q in row.ljust(3))}" for i, (t, r, n, c) in enumerate(RECIPES) if isinstance(c, Grid)]
o += [f"make\t{b}\t{i}\t{r}\t{n}\t{','.join(f'{U.cell(U.SLOTS[b][s][1])}:{k}:{x}' for s, (k, x) in p.items())}" for b, m in U.MAKES.items() for i, r, n, p in m]
o += [f"slot\t{s}\t{U.cell(q)}" for s, (_, q, _) in U.SLOTS['attach_bench'].items()]
import guns
o += [f"gun\t{g}\t{s}\t" + ",".join(f"{k}:{float(v)}" for k, v in guns.stats(g, s).items() if isinstance(v, (int, float))) for g, s in guns.variants()]
o += [f"part\t{k}\t{guns.SLOTS[d['slot']]}\t0\t{','.join(d['fits'])}" for i, (k, d) in enumerate(guns.PARTS.items())]
open("cases.txt", "w", encoding="utf8", newline="\n").write("\n".join(o) + "\n")
