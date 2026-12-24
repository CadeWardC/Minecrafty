"""Builds the wiki in docs/wiki from the same numbers the packs are made of, so it can't be out of date. Run: python tools/wiki/build.py  (needs pillow and numpy)
Pictures come from pictures.py and only have to be made again when a model, a building or an item changed."""
import os, sys, json, math, html, re
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "../.."); sys.path.insert(0, os.path.join(R, "tools/wasteland"))
from data import *
import guns as G, cars as C, undead as U, skills as S, people as P, world as W
OUT = os.path.join(R, "docs/wiki"); esc = html.escape; T = {n: rs for n, _, rs in TABS}
RP = json.load(open(R + "/Wasteland_Addon/Wasteland_RP/manifest.json"))["header"]; BP = json.load(open(R + "/Wasteland_Addon/Wasteland_BP/manifest.json"))["header"]; VER = BP["version"]; REPO = "https://github.com/CadeWardC/Minecrafty"

# ---------------------------------------------------------------- pages: file -> (name, icon, one line)
PAGES = {"start": ("Start here", "scrap", "Your first day, in six steps"), "controls": ("Controls", "wheel", "Every button, for Java and Bedrock"), "make": ("How to make", "receiver", "Guns, cars and walls, step by step"), "items": ("Items & recipes", "steel", "What it is and how to get it"), "guns": ("Guns", "rifle", "Eight guns, three scopes"), "zombies": ("Zombies", "rotten_flesh", "Six kinds, nights and hordes"), "defenses": ("Defenses", "barricade_steel", "Walls, traps and turrets"),
         "vehicles": ("Vehicles", "truck", "Six cars, four aircraft"), "world": ("Places & loot", "crude_oil", "Where to go, what to find"), "survivors": ("Survivors", "medkit", "Traders, air drops, the hunter"), "skills": ("Skills", "repair_kit", "Nine skills, up to level 50"), "server": ("Servers & commands", "gun_bench", "Set up, update, test")}
# the game's own items: key -> (name, picture)
GAME = {"iron_ingot": ("Iron Ingot", "iron"), "raw_iron": ("Raw Iron", "raw_iron"), "string": ("String", "string"), "planks": ("Planks", "planks"), "crafting_table": ("Crafting Table", "crafting_table"), "gun_bench": ("Gunsmithing Bench", "gun_bench"), "rotten_flesh": ("Rotten Flesh", "rotten_flesh"), "bread": ("Bread", "bread"), "cooked_beef": ("Steak", "steak"), "golden_apple": ("Golden Apple", "golden_apple"), "water_bucket": ("Water Bucket", "water_bucket"),
        "oak_sapling": ("Oak Sapling", "sapling"), "torch": ("Torch", "torch"), "gold_ingot": ("Gold Ingot", "gold"), "diamond": ("Diamond", "diamond"), "emerald": ("Emerald", "emerald"), "copper_ingot": ("Copper Ingot", "copper")}
def nm(k): return GAME[k][0] if k in GAME else name(k) if any(k in d for d in (CARS, DEVICES, GUNS, ITEMS, VANILLA)) else k.replace("_", " ").title()
def pic(k): p = GAME[k][1] if k in GAME else k; return p if os.path.exists(f"{OUT}/img/i/{p}.png") else None
def url(k):
    f = "guns" if k in GUNS or k in SCOPES else "vehicles" if k in CARS else "defenses" if k in DEVICES else "items" if k in ITEMS or k in ("gun_bench", "gunpowder") else None
    return f and f"{f}.html#{k}"
def icon(k, size=32): return f'<img class="px" src="img/i/{pic(k)}.png" width="{size}" height="{size}" alt="" loading="lazy">' if pic(k) else ""
def it(k, n=1, after=""):
    a = f'{icon(k, 24)}{f"<b>{n}</b> " if n != 1 else ""}{esc(nm(k))}{after}'; u = url(k); return f'<a class="it" href="{u}">{a}</a>' if u else f'<span class="it">{a}</span>'
def cost(d): return '<div class="its">' + "".join(it(k, n) for k, n in d.items()) + "</div>"
def J(x, tag="span"): return f'<{tag} class="java">{x}</{tag}>'
def B(x, tag="span"): return f'<{tag} class="bed">{x}</{tag}>'
def bar(label, v, top, text, cls=""): return f'<div class="bar {cls}"><span>{label}</span><i><b style="width:{max(2, round(v / top * 100))}%"></b></i><em>{text}</em></div>'
def img(n, alt, cls="", lazy=True):
    from PIL import Image
    w, h = Image.open(f"{OUT}/img/{n}.webp").size; return f'<img class="{cls}" src="img/{n}.webp" width="{w}" height="{h}" alt="{esc(alt)}"{" loading=lazy" if lazy else ""}>'
def table(head, rows, cls=""): return f'<div class="tw"><table class="{cls}"><thead><tr>{"".join(f"<th>{h}</th>" for h in head)}</tr></thead><tbody>{"".join("<tr>" + "".join(f"<td data-l=\"{re.sub("<.*?>", "", h)}\">{c}</td>" for h, c in zip(head, r)) + "</tr>" for r in rows)}</tbody></table></div>'
def facts(*f): return '<dl class="facts">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in f) + "</dl>"
def tip(x): return f'<p class="tip">{x}</p>'
def band(cls, body, id=""): return f'<section class="band {cls}"{f" id={id}" if id else ""}><div class="in">{body}</div></section>'
mins = lambda a, b: f"{a // 60}–{b // 60} min"
kmh = lambda c: round(c["max"] * .072)

# ---------------------------------------------------------------- what things cost from nothing, and where they turn up
MADE = {}
for t, rs in T.items():
    if t != "Salvage":
        for r, n, c in rs: MADE.setdefault(r, (n, c))
def raw(k, n=1, out=None):
    out = {} if out is None else out
    if k in MADE and k != "gunpowder" and k != "steel":
        a, c = MADE[k]; [raw(q, x * n / a, out) for q, x in c.items()]
    else: out[k] = out.get(k, 0) + n
    return out
def scratch(k): d = raw(k); return cost({q: math.ceil(x - 1e-9) for q, x in sorted(d.items(), key=lambda q: (q[0] != "steel", q[0] != "scrap", -q[1]))})
KIND = dict(kitchen="Kitchens", home="Homes", office="Offices", shop="Shops", medical="Clinics", police="Police stations", military="Military crates", garage="Garages", hangar="Hangars", oil="Oil rigs", farm="Farms")
def found(k):
    l = []
    for q, items in W.LOOT.items():
        w = sum(i[1] for i in items); me = [i for i in items if i[0].split(":")[-1] == k]
        if me: l.append((me[0][1] / w, KIND[q]))
    return [n for _, n in sorted(l, reverse=True)]
PRICE = {k: (t, n, p) for t, d in P.TRADERS.items() for k, n, p in d["sells"]}

# ---------------------------------------------------------------- the pages
def grid(shape, key):
    s = [(r + "   ")[:3] for r in shape] + ["   "] * (3 - len(shape)); return '<div class="grid" role="img" aria-label="Crafting pattern">' + "".join(f'<span title="{esc(nm(key[c]))}">{icon(key[c], 32)}</span>' if c != " " else "<span></span>" for r in s for c in r) + "</div>"
def loose(items): n = {}; [n.__setitem__(i, n.get(i, 0) + 1) for i in items]; return grid(["".join(chr(65 + list(n).index(i)) for i in items[q:q + 3]) for q in range(0, len(items), 3)], {chr(65 + i): k for i, k in enumerate(n)})
def craft(k): r, n, s, i = CRAFT[k]; return f'<figure class="craft">{grid(s, i) if s else loose(i)}<span class="to" aria-hidden="true"></span><span class="out">{icon(r, 48)}{f"<b>{n}</b>" if n > 1 else ""}</span><figcaption>{esc(nm(r))}</figcaption></figure>'
def smelt(a): r = SMELT[a][0]; return f'<figure class="craft one"><div class="grid"><span title="{esc(nm(a))}">{icon(a, 32)}</span></div><span class="to fire" aria-hidden="true"></span><span class="out">{icon(r, 48)}</span><figcaption>Smelt {esc(nm(a))}</figcaption></figure>'

def start():
    step = lambda k, t, x: f'<li>{icon(k, 64)}<div><h3>{t}</h3>{x}</div></li>'
    return head("start", '<p>Dead earth, ruined cities, zombies day and night. Bring a friend.</p>', "street", photo=True) + band("pale", '<h2>Your first day</h2><ol class="steps">' + "".join([
        step("scrap", "Search a ruin", f'<p>Loot is in barrels. Take scrap, food and ammo. Zombies drop scrap too.</p>'),
        step("steel", "Smelt steel", f'<p>4 scrap make a bundle. Smelt it. Raw iron with coal works too.</p>'),
        step("gun_bench", "Build the bench", f'<p>3 steel, 4 planks, a crafting table. Guns, cars and turrets are made here.</p>'),
        step("pistol", "Make a pistol", f'<p>Four parts, or find one in a police station. <a href="make.html#pistol">Step by step</a></p>'),
        step("barricade_steel", "Wall yourself in", f'<p>A <a href="zombies.html#hordes">horde</a> comes every {mins(U.HORDE["low"], U.HORDE["high"])}. Zombies dig through plain walls. Loot by day: <a href="zombies.html#night">nights</a> are worse.</p>'),
        step("buggy", "Get some wheels", f'<p>Fix a wreck from a garage, or <a href="vehicles.html">build your own</a>.</p>')]) + "</ol>") + band("dark", f'<h2>From scrap to steel</h2><p>Smelt a bundle or a blend. A blast furnace is twice as fast.</p><div class="crafts">{craft("scrap_bundle")}{craft("steel_blend_ingot")}{smelt("scrap_bundle")}</div>') + band("", f'<h2>Good to know</h2><div class="three"><div><h3>Dying costs levels</h3><p>About half of ' + " to ".join(map(str, S.DEATH["skills"])) + ' skills, picked at random. Your gear stays where you died.</p></div><div><h3>Barrels fill up again</h3><p>About an hour after you open them. Oil rigs take 20 minutes.</p></div><div><h3>It never rains</h3><p>Find water at farms, in city parks and in caves.</p></div></div>' + '<p class="go"><a class="btn" href="../index.html#install">Download and install</a><a class="btn two" href="controls.html">Learn the controls</a></p>')
def controls():
    k = lambda *q: " + ".join(f"<kbd>{x}</kbd>" for x in q); two = lambda j, b: J(j) + B(b)
    def rows(t, r, id): return f'<div class="keys" id="{id}"><h2>{t}</h2><dl>' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in r) + "</dl></div>"
    guns = rows("Guns", [("Fire", two(k("Right-click"), k("Use"))), ("Aim", k("Sneak")), ("Reload", two(k("F") + ", or fire when empty", k("Punch") + " the air, or fire when empty")), ("Fit a scope", "Hold the gun, open the bench")], "guns")
    cars = rows("Cars", [("Get in", two(k("Right-click"), k("Use"))), ("Drive", two(k("W") + " " + k("S"), "Forward and back")), ("Steer", two("Look, or " + k("A") + " " + k("D"), "Look there, or push the stick to the side")), ("Brake", two(k("S"), "Pull back") + ". Let go and it rolls on"), ("Get out", k("Sneak")), ("Open the trunk", two(k("Right-click") + " the back", k("Sneak", "Use"))), ("Fuel and repair", "Use a Fuel Can or Repair Kit on it"), ("Pick it up", k("Sneak", "Punch") + ", empty trunk")], "cars")
    heli = rows("Helicopters", [("Up", two(k("Space"), k("Jump")) + ". It rises slowly, then faster"), ("Down", two(k("Ctrl"), k("Sneak"))), ("Fly", "Hold forward. It goes where you look"), ("Turn", two("Look, or " + k("A") + " " + k("D"), "Look")), ("Hover", "Let go early. It drifts on a little"), ("Jump out", two(k("Sneak"), k("Jump", "Sneak")) + ", with a parachute")], "heli")
    plane = rows("Planes", [("Take off", "Hold forward on flat ground, then " + two(k("Space"), k("Jump")) + ". The nose comes up first"), ("Down", two(k("Ctrl"), k("Sneak"))), ("Fly", "It goes where you look"), ("Slow down", two(k("S"), "Pull back")), ("Land", "Hold down. It levels out by itself. Then brake"), ("Too slow?", "The nose drops. Hold forward"), ("Out of a dive", "Pull up early. It takes a moment")], "plane")
    base = rows("Base", [("Open the bench", two(k("Right-click"), k("Use"))), ("Pick up the bench", two(k("Sneak", "Punch"), "Mine it")), ("Repair a barricade", two("Hold " + k("Right-click") + " with a Repair Kit", k("Use") + " a Repair Kit on it")), ("Load a turret", two(k("Right-click") + ", put Pistol Ammo in", k("Use") + " Pistol Ammo on it")), ("Heal", "Hold " + two(k("Right-click"), k("Use")) + " with a Bandage")], "base")
    chat = rows("Chat", [("Your skills", two("<code>/trigger wl.skills</code>", "<code>/wl:skills</code>")), ("Find the air drop", two("<code>/trigger wl.drop</code>", "<code>/wl:drop</code>"))], "chat")
    return head("controls", "<p>Pick your edition. It is remembered on every page.</p>" + ED.replace('class="ed"', 'class="ed big"'), "heli") + band("pale", f'<div class="keyset">{guns}{cars}{heli}{plane}{base}{chat}</div>' + B(tip("On a phone, tap Sneak again and again to go down. Each tap counts for about half a second."), "div") + tip("Aiming means sneaking, and sneaking gets you out of a car. Fire from the hip."))
def items():
    def row(k, how, extra=""):
        f, p = found(k), PRICE.get(k); where = ", ".join(f[:3]); L = [f"<span>Found in {esc(where.lower())}</span>"] if f else []
        if p: L.append(f'<span><a href="survivors.html#{p[0]}">{P.TRADERS[p[0]]["name"]}</a>: {p[2]} scrap{f" for {p[1]}" if p[1] > 1 else ""}</span>')
        return f'<li id="{k}">{icon(k, 48)}<div><h3>{esc(nm(k))}</h3><p>{esc(ITEMS[k][3] if k in ITEMS else extra)}</p></div><div class="how">{how}<small>{"".join(L)}</small></div></li>'
    bench = lambda k: (lambda n, c: cost(c) + (f"<small><span>Makes {n}</span></small>" if n > 1 else ""))(*MADE[k]); sec = lambda t, ks, how: f'<h2>{t}</h2><ul class="rows">' + "".join(row(k, how(k)) for k in ks) + "</ul>"
    mats = {"scrap": "<p>Zombies, barrels, or salvage at the bench</p>", "scrap_bundle": cost({"scrap": 4}), "steel_blend": cost({"iron_ingot": 1, "coal": 1}), "steel": "<p>Smelt a Scrap Bundle or Steel Blend</p>", "fat": "<p>Cows, pigs, sheep and chickens</p>", "empty_can": cost({"steel": 6}) + "<small><span>Makes 2</span></small>", "crude_oil": "<p>Barrels at oil rigs</p>", "fuel_can": cost({"fat": 4, "coal": 1, "empty_can": 1}) + "<small><span>Or smelt Crude Oil</span></small>"}
    med = {"bandage": cost({"string": 2, "paper": 2}) + "<small><span>Makes 2. No bench needed</span></small>", "medkit": "<p>Only found or bought</p>"}
    return head("items", "<p>Click an ingredient to see how to make it.</p>", None, '<div class="wall">' + "".join(icon(k, 64) for k in ("steel", "fuel_can", "engine", "barrel", "medkit", "wheel", "ammo_rifle", "battery", "lens", "rotor", "scrap", "repair_kit", "ammo_shell", "propeller", "crude_oil", "magazine")) + "</div>") + band("pale", '<h2 id="gun_bench">Made by hand</h2><div class="crafts">' + "".join(craft(k) for k in ("scrap_bundle", "steel_blend_ingot", "empty_can", "biodiesel", "bandage", "gun_bench")) + "</div>") + band("", sec("Materials", mats, mats.get) + sec("Medicine", med, med.get) + "<h2>Ammo</h2><ul class=rows>" + "".join(row(k, bench(k), "Goes into all ammo") for k in ("ammo_pistol", "ammo_magnum", "ammo_shell", "ammo_rifle", "gunpowder")) + "</ul>") + band("pale", sec("Gun parts", ("barrel", "receiver", "trigger", "stock", "magazine", "lens"), bench) + sec("Vehicle parts", ("engine", "wheel", "battery", "chassis", "wing", "propeller", "rotor", "repair_kit"), bench)) + band("dark", '<h2 id="salvage">Salvage</h2><p>Turn junk into scrap at the bench.</p><div class="swap">' + "".join(f'<div>{it(*list(c.items())[0])}<span class="to"></span>{it("scrap", n)}</div>' for _, n, c in T["Salvage"]) + "</div>")
def guns():
    top = lambda f: max(f(g) for g in GUNS.values()); dmg = lambda g: g["damage"] * g["pellets"]; rate = lambda g: 20 / g["delay"]; out = []
    for k, g in GUNS.items():
        hits = lambda m: math.ceil(20 / (dmg(g) * m)); once = lambda n: "1 shot" if n == 1 else f"{n} shots"
        out.append(f'<li id="{k}" data-damage="{dmg(g)}" data-rate="{rate(g):.2f}" data-range="{g["range"]}" data-mag="{g["mag"]}"><div class="gun">{img("gun_" + k, g["name"])}</div><div><h3>{g["name"]}</h3><p>{esc(g["tip"])}</p>{bar("Damage", dmg(g), top(dmg), f"{g["damage"]} × {g["pellets"]}" if g["pellets"] > 1 else g["damage"])}{bar("Fire rate", rate(g), top(rate), f"{rate(g):.1f} a second")}{bar("Range", g["range"], top(lambda g: g["range"]), f"{g["range"]} blocks")}{bar("Magazine", g["mag"], top(lambda g: g["mag"]), g["mag"])}</div>'
                   f'<div>{facts(("Kills a walker", once(hits(1)) + (f", head {hits(2)}" if hits(1) > 1 else "")), ("Trigger", "Hold" if g["auto"] else "Click"), ("Ammo", it(g["ammo"])), ("Scopes", "".join(it(s) for s in g["scopes"])))}<h4>Cost</h4>{cost(MADE[k][1])}<p><a class="btn" href="make.html#{k}">Step by step</a></p></div></li>')
    sc = "".join(f'<div id="{k}">{icon(k, 64)}<h3>{s["name"]}</h3>{facts(("Zoom", J("10×") + B("8×") if k == "sniper" else f"{s["zoom"]}×"), ("Range", f"+{round(s["range"] * 100 - 100)}%"), ("Spread", f"−{round(100 - s["spread"] * 100)}%"), ("Recoil", f"−{round(100 - s["recoil"] * 100)}%"))}{cost(MADE[k][1])}<p><a href="make.html#{k}">Step by step</a></p></div>' for k, s in SCOPES.items())
    return head("guns", "<p>Headshots do double damage. Past its range a bullet does half.</p>", None, '<div class="rack">' + img("gun_hunting", "Hunting Rifle", lazy=False) + img("gun_lmg", "LMG", lazy=False) + img("gun_pump", "Pump Shotgun", lazy=False) + "</div>") + band("pale", '<div class="sort" role="group" aria-label="Sort by"><span>Sort by</span><button data-s="damage">Damage</button><button data-s="rate">Fire rate</button><button data-s="range">Range</button><button data-s="mag">Magazine</button></div><ul class="big guns">' + "".join(out) + "</ul>") + band("dark", f'<h2 id="scopes">Scopes</h2><p>Hold the gun at the bench and choose Fit a Scope.</p><div class="three">{sc}</div>' + J(tip("Zoom needs FOV Effects at 100% under Options > Accessibility. With the sniper scope, hold right-click to look and let go to fire."), "div") + B(tip("Guns show as flat items in your hand. Recoil is a camera shake."), "div") + tip("Bullets don’t hurt other players."))
ABOUT = dict(walker="Slow, but never alone.", runner="Fast and weak. Shoot first.", spitter="Spits acid. Leave the puddle.", bomber="Hisses, then blows a hole in your wall.", screamer=f"Calls {U.SCREAM['calls']} more. Kill it first.", tank="Throws rocks, smashes walls. Bring friends.")
def zombies():
    N = U.NIGHT
    line = '<div class="lineup">' + "".join(f'<a href="#{k}" style="--h:{m["scale"] * 100:.0f}">{img(k, m["name"], lazy=False)}</a>' for k, m in U.MOBS.items()) + "</div>"
    out = "".join(f'<li id="{k}"><div class="who">{img(k, m["name"])}</div><div><h3>{m["name"]}</h3><p>{ABOUT[k]}</p>{bar("Health", m["hp"], 200, m["hp"])}{bar("Speed", m["speed"], .36, f"{m["speed"] / .23 * 100:.0f}%")}{bar("Hit", m["damage"], 12, f"{m["damage"] / 2:g} heart{"s" * (m["damage"] != 2)}")}</div><div>{facts(("How common", f"{m["weight"] / 10:g}%"), ("Against walls", f"{m["dig"]}× a walker" if m["dig"] > 1 else "Normal"))}<h4>Drops</h4><div class="its">{"".join(it(i, 1, f" <small>{lo}–{hi}, {c}%</small>" if hi > lo else f" <small>{c}%</small>") for i, c, lo, hi in m["loot"])}</div></div></li>' for k, m in U.MOBS.items())
    tough = "".join(bar(n, U.TOUGH[k], 60, f"{U.TOUGH[k]} hits") for n, k in (("Glass, wool, leaves", "soft"), ("Wood, dirt, sand", "wood"), ("Stone", "stone"), ("Metal, deepslate", "hard"))) + bar("Wooden Barricade", U.DEVICES["barricade_wood"]["hp"], 60, "60 hits", "good")
    return head("zombies", "<p>None of them burn in daylight.</p>", None, line) + band("dark split", f'<div><h2 id="night">After dark</h2><p>Loot by day. Be home by night. Chat warns you when the sun goes down.</p></div>{facts(("Lasts", f"About {round((N["end"] - N["start"]) / 1200)} minutes"), ("Speed", f"{N["speed"]}% faster"), ("They notice you", f"From {N["sight"][1]} blocks, not {N["sight"][0]}"), ("Special kinds", f"{round(300 / (1 - N["kinds"] / 1000) / 10)}% of zombies, not 30%"), ("Hordes", f"{N["horde"]}% bigger"), ("Scavenging XP", f"{N["xp"]}× per kill"))}') + band("pale", f'<ul class="big">{out}</ul>') + band("dark split", f'<div><h2 id="hordes">Hordes</h2><p>You hear them first.</p></div>{facts(("Every", mins(U.HORDE["low"], U.HORDE["high"])), ("Zombies", "–".join(map(str, U.HORDE["size"]))), ("With friends", f"{U.HORDE["friend"]} more for each one near you"), ("At night", f"{N["horde"]}% bigger"), ("From", J(f"{U.HORDE["distance"]} blocks away") + B("32 blocks away")), ("Big servers", f"One horde per {U.HORDE["share"]} players"), ("Limit", f"{U.LIMIT["near"]} near you, {U.LIMIT["all"]} in all"), ("Peaceful", "None"))}') + band("", f'<div class="split"><div><h2 id="walls">What your walls take</h2><p>Zombies only dig when they are after you and stuck. One hits twice a second. Obsidian never breaks.</p><p><a class="btn" href="defenses.html">Build defenses</a></p></div><div class="bars wide">{tough}</div></div>')
def defenses():
    what = dict(barricade_wood="Holds them for a while.", barricade_steel="Four times as tough.", spikes="Hurts whatever walks over it.", wire="Slows them to a crawl.", mine="One big bang. Blocks are safe.", turret="Shoots by itself.")
    st = dict(barricade_wood=[("Takes", "60 hits")], barricade_steel=[("Takes", "240 hits")], spikes=[("Damage", f"{U.TRAP["spikes"]} every half second"), ("Lasts", "120 uses")], wire=[("Damage", f"{U.TRAP["wire"]} a second")], mine=[("Damage", U.TRAP["mine"]), ("Reach", "3.5 blocks")], turret=[("Damage", f"{U.TURRET["damage"]}, twice a second"), ("Reach", f"{U.TURRET["range"]} blocks"), ("Uses", it("ammo_pistol"))])
    out = "".join(f'<li id="{k}"><div class="who">{img("turret", "Auto Turret") if k == "turret" else icon(k, 128)}</div><div><h3>{d["name"]}</h3><p>{what[k]}</p>{facts(*st[k])}</div><div><h4>Cost{f" for {MADE[k][0]}" if MADE[k][0] > 1 else ""}</h4>{cost(MADE[k][1])}<p><a href="make.html#{k}">Step by step</a></p></div></li>' for k, d in DEVICES.items())
    return head("defenses", "<p>All of it comes from the Defenses tab at the bench.</p>", "../../img/defense", photo=True) + band("pale", f'<ul class="big">{out}</ul>') + band("dark", '<div class="three"><div><h3>Repair</h3><p>Use a ' + it("repair_kit") + ' on it.</p></div><div><h3>Pick up</h3><p>Mine it.' + B(" Sneak and punch a turret.") + '</p></div><div><h3>Feed the turret</h3><p>' + J("Open it, or use a hopper.") + B("Use Pistol Ammo on it.") + '</p></div></div>' + tip("Traps and turrets don’t hurt players. A mine does if you stand close.")) 
RIDE = dict(bike="The cheapest way to be fast.", buggy="Fast and light.", muscle="Fast and loud.", truck="Tough, with a big trunk.", van="Room for everything you own.", armored="Slow. Crushes anything.", heli="Lands anywhere.", chopper="Tough, carries a lot.", plane="The fastest way to travel.", cargo="Carries a whole base.")
# where to get what the bench can't make
WAYS = dict(coal="Mine it, or smelt logs into charcoal", bone_meal="Craft it from bones", flint="Dig gravel", stick="2 planks make 4", leather="Cows", glass="Smelt sand", copper="Smelt raw copper", redstone="Mine it deep down", paper="Craft it from sugar cane", scrap="Zombies and barrels", string="Spiders")
TAB = {r: n for n, _, rs in TABS for r, _, _ in rs}
def plan(k, n=1):
    """What goes into n of something: (parts to make first, things to collect). Counts whole batches."""
    parts, get = {}, {}
    for q, x in MADE[k][1].items():
        if q in MADE and q != "steel": parts[q] = parts.get(q, 0) + x * n
        else: get[q] = get.get(q, 0) + x * n
    for q, x in parts.items():
        for r, y in MADE[q][1].items(): assert r not in MADE, r; get[r] = get.get(r, 0) + y * math.ceil(x / MADE[q][0])
    return parts, get
def guide(k):
    parts, get = plan(k); steel = get.pop("steel", 0); need = {**get}; need["scrap"] = need.get("scrap", 0) + 4 * steel; total = need["scrap"]; need = {q: x for q, x in sorted(need.items(), key=lambda q: (q[0] != "scrap", -q[1])) if x}
    spots = lambda q: found(VANILLA[q][2][0] if q in VANILLA else q)[:2]; where = lambda q: WAYS[q] + (", or look in " + " and ".join(spots(q)).lower() if spots(q) and q != "scrap" else "")
    step = lambda t, x: f"<li><h3>{t}</h3>{x}</li>"; s = []
    s.append(step("Collect", '<ul class="list">' + "".join(f"<li><label><input type=checkbox>{icon(q, 32)}<b>{x}</b> <span>{esc(nm(q))}</span></label><small>{where(q)}</small></li>" for q, x in need.items()) + "</ul>"))
    if steel: s.append(step(f"Smelt {steel} steel", f'<p>In a furnace, with any fuel.</p><div class="flow">{it("scrap", 4 * steel)}<span class="to"></span>{it("scrap_bundle", steel)}<span class="to fire"></span>{it("steel", steel)}</div>'))
    at = lambda t: f'<p>At the bench, tab <b>{t}</b>.</p>'
    if parts:
        tabs = list(dict.fromkeys(TAB[q] for q in parts)); s.append(step("Make the parts", "".join(at(t) + '<ul class="parts">' + "".join(f'<li>{icon(q, 48)}<div><b>{math.ceil(x / MADE[q][0]) * MADE[q][0]} {esc(nm(q))}</b>{cost({r: y * math.ceil(x / MADE[q][0]) for r, y in MADE[q][1].items()})}</div></li>' for q, x in parts.items() if TAB[q] == t) + "</ul>" for t in tabs)))
    n = MADE[k][0]; s.append(step(f"Build {'it' if n == 1 else f'{n} of them'}", at(TAB[k]) + cost(MADE[k][1])))
    if k in GUNS:
        a = GUNS[k]["ammo"]; m, c = MADE[a]; s.append(step("Load it", f'<p>It comes empty. {m} {esc(nm(a))} cost:</p>{cost(c)}<p>Then ' + J("press <kbd>F</kbd>") + B("<kbd>Punch</kbd> the air") + ' to reload. <a href="#gunpowder">Make gunpowder</a></p>'))
    elif k in SCOPES: s.append(step("Fit it", "<p>Hold the gun, open the bench, choose <b>Fit a Scope</b>.</p>"))
    elif k in CARS: s.append(step("Fuel it", f'<p>Place it on the ground. The tank is empty: use up to {CARS[k]["cans"]} {it("fuel_can")} on it.</p>'))
    elif k in DEVICES: s.append(step("Place it", "<p>" + ("Then load it with " + it("ammo_pistol") + "." if k == "turret" else "Put it down like a block.") + "</p>"))
    pics = img("gun_" + k, nm(k)) if k in GUNS else img(k, nm(k)) if k in CARS or k == "turret" else icon(k, 128)
    return f'<article class="guide" id="{k}"><div class="what">{pics}<div><h2>{esc(nm(k))}</h2>{f"<p>{total} scrap in all</p>" if total else ""}</div></div><ol class="todo">{"".join(s)}</ol></article>'
def make():
    group = (("Guns", sorted(GUNS, key=lambda k: raw(k)["steel"])), ("Scopes", SCOPES), ("Defenses", DEVICES), ("Cars", C.LAND), ("Aircraft", C.AIR), ("Ammo and kits", ("ammo_pistol", "ammo_magnum", "ammo_shell", "ammo_rifle", "gunpowder", "repair_kit")))
    pick = "".join(f'<div><h3>{n}</h3><div class="picks">{"".join(f"<a href=#{k}>{icon(k, 32)}{esc(nm(k))}</a>" for k in ks)}</div></div>' for n, ks in group)
    return head("make", "<p>Pick something and follow the steps.</p>", None, '<div class="rack bench">' + img("gun_smg", "SMG", lazy=False) + img("truck", "Pickup Truck", lazy=False) + img("turret", "Auto Turret", lazy=False) + "</div>") + band("dark", f'<h2 id="bench">First, the bench</h2><p>Everything here is made at the Gunsmithing Bench. You need it once.</p><div class="crafts">{craft("scrap_bundle")}{smelt("scrap_bundle")}{craft("gun_bench")}</div>') + band("sand", f'<h2>What do you want to make?</h2><div class="pick">{pick}</div>') + band("pale guides", "".join(guide(k) for _, ks in group for k in ks))
def pickup(d):
    """Seconds from standing to full speed on the ground, the same sums as car/ease in the packs."""
    v = r = t = 0
    while v < d["max"] * .98:
        w = max(1, (d["max"] - v) // C.NEAR); r += min(d["jerk"], max(-d["jerk"], min(d["accel"], w) - r)); v += r; t += 1
    return t / 20
def vehicles():
    def one(k):
        d = CARS[k]; air = k in C.AIR; slots = len(d["trunks"]) * 27
        return f'<li id="{k}"><div class="ride">{img(k, d["name"])}</div><div><h3>{d["name"]}</h3><p>{RIDE[k]}</p>{bar("Speed", d["max"], 1400, f"{kmh(d)} km/h")}{bar("Pickup", 3 / pickup(d), 1, f"{pickup(d):.0f} s to top")}{bar("Health", d["hp"], 700, d["hp"])}{"" if air else bar("Ramming", d["ram"] * d["max"], 90 * 580, f"{round(d["ram"] * d["max"] / 1000)} damage")}{bar("Full tank", d["can"] * d["cans"], 6000, f"{d["can"] * d["cans"]:,} blocks")}</div><div>{facts(("Seats", len(d["seats"])), ("Trunk", "None" if not slots else f"{slots} slots" if slots <= 54 else J(f"{slots} slots") + B("54 slots")), ("Fuel Cans", d["cans"]))}<h4>Cost</h4>{cost(MADE[k][1])}<p><a class="btn" href="make.html#{k}">Step by step</a></p></div></li>'
    order = lambda l: "".join(one(k) for k in l); air = ["heli", "chopper", "plane", "cargo"]
    fly = f'<div class="split" id="flying"><div><h2>How to fly</h2><p>Sit in the first seat with fuel in the tank.</p><p><a class="btn" href="controls.html#heli">All controls</a></p></div>{facts(("Go", "Hold forward, look where you want to go"), ("Up", J("<kbd>Space</kbd>") + B("<kbd>Jump</kbd>")), ("Down", J("<kbd>Ctrl</kbd>") + B("<kbd>Sneak</kbd>")), ("Plane runway", "About 25 blocks. Cargo Plane 35"), ("Jump out", J("<kbd>Sneak</kbd>") + B("<kbd>Jump</kbd> + <kbd>Sneak</kbd>") + ". You have a parachute"), ("Out of fuel", "A plane glides. A helicopter drops"))}</div>'
    return head("vehicles", "<p>Build one, or fix a wreck from a garage or an airfield.</p>", None, '<div class="fleet">' + "".join(img(k, CARS[k]["name"], k, lazy=False) for k in ("chopper", "armored", "muscle", "bike")) + "</div>") + band("pale", f'<h2 id="cars">Cars</h2><ul class="big rides">{order(C.LAND)}</ul>') + band("dark", fly) + band("pale", f'<h2 id="aircraft">Aircraft</h2><ul class="big rides">{order(air)}</ul>') + band("", f'<h2 id="repair">Fuel and repair</h2><div class="three"><div>{icon("fuel_can", 64)}<h3>Fuel</h3><p>New ones have an empty tank. Use a Fuel Can on it.</p></div><div>{icon("repair_kit", 64)}<h3>Repair</h3><p>Repair Kit +{C.FIX["repair_kit"]}, steel +{C.FIX["steel"]}, scrap +{C.FIX["scrap"]}.</p></div><div>{icon("engine", 64)}<h3>Broken?</h3><p>At 0 health it stops. The trunk is safe. Fix it and drive on.</p></div></div>' + tip("Below a quarter of its health it smokes and slows down. People inside take 40% less damage."))
TOWN = ["home", "kitchen", "garage", "shop"]
PLACE = [("city", "City", "Towers, a mall, a hospital with a helipad.", None, 1), ("town", "Town", "Houses, trailers, shops and garages.", TOWN, 1), ("airfield", "Airfield", "Two aircraft you can repair, and their parts.", ["hangar", "military", "office"], 1), ("safe_zone", "Safe zone", "Three traders. No monsters, no fighting.", [], .5), ("bunker", "Bunker", "The best guns, down the stairs. Shown without its roof.", ["military", "medical", "kitchen", "garage"], 1), ("oil_rig", "Oil rig", "Crude oil. Fills up again every 20 minutes.", ["oil"], 1), ("radio_tower", "Radio tower", "Military loot at the top. Climb the ladder.", ["military", "police", "office"], 1), ("gas_station", "Gas station", "Car parts, fuel and food.", ["garage", "shop"], 1), ("farm", "Farm", "Seeds, animal fat, and a well with water.", ["farm", "home", "kitchen"], 1), ("camp", "Camp", "Tents and military crates.", ["military", "medical"], .5)]
def world():
    tot = sum(W.STRUCTURES[k][5] for k in W.SETS["sites"][3]); out = ""
    for k, n, x, kinds, part in PLACE:
        share = W.STRUCTURES["camp" if k == "safe_zone" else k][5] * part / tot; loot = "Every kind of barrel" if kinds is None else " ".join(f'<a href="#loot-{q}">{KIND[q]}</a>' for q in kinds) or '<a href="survivors.html">Traders instead</a>'
        out += f'<li id="{k}">{img(k, n)}<div><h3>{n}</h3><p>{x}</p>{facts(("How common", f"{share * 100:.0f}%"), ("Barrels", loot))}</div></li>'
    loot = ""
    for k, l in W.LOOT.items():
        w = sum(i[1] for i in l); ours = sorted((i for i in l if ":" not in i[0]), key=lambda i: -i[1]); rest = [nm(i[0].split(":")[1]) for i in l if ":" in i[0]]
        loot += f'<li id="loot-{k}"><h3>{KIND[k]}</h3><p>{"–".join(map(str, W.ROLLS[k]))} things in a barrel</p><div class="its">' + "".join(it(i, 1, f" <small>{100 * q / w:.0f}%</small>") for i, q, *_ in ours) + "</div>" + (f'<p class="also">Also {esc(", ".join(rest).lower())}</p>' if rest else "") + "</li>"
    return head("world", "<p>There is a place like these about every 250 blocks, forever.</p>", "../../img/town", photo=True) + band("pale", f'<ul class="places">{out}</ul>' + J(tip("With cheats on, find one with <code>/locate structure wl:city</code>."), "div")) + band("dark", f'<h2 id="loot">What is in the barrels</h2><p>The chance for each thing you find. Barrels fill up again after about an hour.</p><ul class="loot">{loot}</ul>')
def survivors():
    tr = "".join(f'<li id="{k}"><div class="who">{img("trader_" + k, t["name"])}</div><div><h3>{t["name"]}</h3><p>“{esc(t["hello"])}”</p><ul class="shop">' + "".join(f"<li>{it(i, n)}<b>{p}</b></li>" for i, n, p in t["sells"]) + "</ul></div></li>" for k, t in P.TRADERS.items()); D, Q = P.DROP, P.HUNTER
    loot = lambda k: '<div class="its">' + "".join(it(i.split(":")[-1]) for i, *_ in sorted(P.LOOT[k], key=lambda q: -q[1])) + "</div>"
    return head("survivors", "<p>Some want your scrap. Others want everything.</p>", None, '<div class="lineup people">' + "".join(f'<span style="--h:100">{img(k, a, lazy=False)}</span>' for k, a in (("trader_doctor", "Doctor"), ("trader_guns", "Gun Dealer"), ("trader_garage", "Mechanic"), ("raider", "Raider"))) + "</div>") + band("pale", f'<div class="split"><div><h2 id="safe-zones">Safe zones</h2><p>Rare: about 1 in 24 places. Chat tells you when you find one.</p>{facts(("Inside", "No monsters, no fighting, no building"), ("Money", it("scrap")), ("Hordes and hunters", "Leave you alone"))}</div>{img("safe_zone", "A walled yard with watchtowers and three stalls")}</div>') + band("", f'<h2 id="traders">Traders</h2><p>Prices in scrap.</p><ul class="traders">{tr}</ul><h2 id="sell">Sell to any of them</h2><ul class="shop sell">' + "".join(f"<li>{it(i, n)}<b>{p}</b></li>" for i, n, p in P.BUYS) + "</ul>") + band("dark", f'<div class="split"><div class="pic">{img("crate", "A crate under a red and white parachute")}</div><div><h2 id="air-drops">Air drops</h2><p>Follow the smoke. {D["guards"]} raiders or more are waiting.</p>{facts(("Every", mins(D["low"], D["high"])), ("Where", f"{D["near"]}–{D["far"]} blocks from someone"), ("Stays", f"{D["stay"] // 60} min"), ("Raiders", f"{P.RAIDER["hp"]} health, shoot from {P.RAIDER["range"]} blocks"))}<h4>Inside</h4>{loot("airdrop")}</div></div>') + band("pale", f'<div class="split"><div><h2 id="hunter">The hunter</h2><p>It comes for anyone who stays alive for {Q["lived"] // 1200} minutes. Get under a roof, or shoot it down.</p>{facts(("Every", mins(Q["low"], Q["high"])), ("Health", Q["hp"]), ("Fires", f"{Q["shots"]} shots, then {Q["rest"] // 20} seconds of quiet"), ("Gives up", f"After {Q["bored"] // 1200} min without seeing you"), ("Best gun", it("hunting")))}<h4>Leaves behind</h4>{loot("hunter")}</div><div class="pic">{img("hunter", "A black and red helicopter")}</div></div>')
SKILL_PICS = ("rifle", "machete", "sneak", "medkit", "scrap", "pick", "barricade_steel", "wheel", "repair_kit")
def skills():
    out = "".join(f'<li id="{k}" style="--c:{c}">{icon(i, 64)}<div><h3>{d["name"]}</h3><p>{esc(d["how"])}</p></div><div>' + "".join(f'<div class="perk" data-r="{r}"><i><b style="width:{min(100, r * 5)}%"></b></i><span>{esc(t).replace("{}%", f"<b>{r * 5}%</b>")}</span></div>' for r, t in d["perks"].values()) + "</div></li>" for (k, d), i, c in zip(S.SKILLS.items(), SKILL_PICS, ("#a3201b",) * 9)); total = sum(S.NEED[0] + S.NEED[1] * i for i in range(S.MAX)); X = S.XP
    return head("skills", "<p>You get better at whatever you do. Every level counts.</p>", None, '<div class="wall nine">' + "".join(icon(k, 96) for k in SKILL_PICS) + "</div>") + band("pale", f'<div class="level"><label for="lvl">Level <output id="lv">50</output></label><input id="lvl" type="range" min="0" max="{S.MAX}" value="{S.MAX}"><p id="xp">{total:,} XP in all</p></div><ul class="skills">{out}</ul>') + band("dark split", f'<div><h2>What gives XP</h2><p>The first level takes {S.NEED[0]}. Each one after that takes {S.NEED[1]} more.</p></div>{facts(("Zombie killed", f"{X["kill"]}, at night {X["kill"] * U.NIGHT["xp"]}"), ("Health taken off by bullets or hits", "1 per point"), ("Health healed", f"{X["heal"]} per point"), ("Zombie surprised", X["ambush"]), ("2 seconds of sneaking past one", X["sneak"]), ("Block dug", X["dig"]), ("Ore dug", X["ore"]), ("Barrel searched", X["loot"]), ("Defense repaired", X["repair"]), (f"{X["trip"]} blocks driven", X["drive"]), (f"{X["fix"]} car health repaired", 1), ("Air drop opened", P.DROP["xp"]), ("Hunter shot down", P.HUNTER["xp"]))}') + band("", '<div class="three"><div><h3>See yours</h3><p>' + J("<code>/trigger wl.skills</code>") + B("<code>/wl:skills</code>") + "</p></div><div><h3>When you die</h3><p>" + " to ".join(map(str, S.DEATH["skills"])) + " skills at random lose about half their levels. The others and your base stay.</p></div><div><h3>No quick tricks</h3><p>Placing and picking up the same wall gives nothing.</p></div></div>")
def server():
    L = lambda f, t=None: f'<a href="../download/{f}">{t or f}</a>'; code = lambda n, h: f'<div class="code"><header><b>{n}</b><button data-copy>Copy</button></header><pre><code>{esc("[\n  {\n    \"pack_id\": \"" + h["uuid"] + "\",\n    \"version\": " + json.dumps(h["version"]) + "\n  }\n]")}</code></pre></div>'
    kit = lambda j, b: J(f"<code>/{j}</code>") + B(f"<code>/{b}</code>")
    kits = [("Bench and materials", "kit"), ("All guns", "kit_guns"), ("Defenses", "kit_defense"), ("All cars", "kit_cars"), ("All aircraft", "kit_air"), ("Every skill at 50", "kit_skills"), ("Call an air drop", "airdrop"), ("Call the hunter", "hunter")]; cmd = [(a, kit("function wl:" + k, "wl:" + k)) for a, k in kits] + [("Start a horde", kit("function wl:horde/start", "wl:horde")), ("Spawn a zombie", kit("function wl:spawn/tank", "summon wl:tank")), ("Build a safe zone", kit("place template wl:haven ~ ~-8 ~", "structure load wl:haven ~ ~-8 ~"))]
    return head("server", f'<p>Bedrock pack version <b>{".".join(map(str, VER))}</b>. Needs Bedrock 1.26.70 or Java 26.2 to 26.4.1.</p>', "airfield") + band("pale", '<h2 id="downloads">Downloads</h2>' + table(["You have", "Get"], [("A phone, console or Windows", L("Wasteland.mcaddon", "Add-on")), ("Bedrock server with a panel, like Crafty", L("Wasteland_BP.zip", "Behavior pack") + " " + L("Wasteland_RP.zip", "Resource pack")), ("Bedrock server, everything in one", L("Wasteland_Bedrock_Server.zip", "Bedrock server zip")), ("Java, single player", L("Wasteland_Datapack.zip", "Datapack") + " " + L("Wasteland_ResourcePack.zip", "Resource pack")), ("Java server", L("Wasteland_Java_Server.zip", "Java server zip"))], "dl")) + band("", f'<h2 id="crafty">Update a Bedrock server in Crafty</h2><ol class="num"><li>Make a backup and stop the server.</li><li>Upload the new {L("Wasteland_BP.zip")} and {L("Wasteland_RP.zip")}.</li><li>Put the new version in both files below. They are in <code>worlds/your world</code>.</li><li>Start the server.</li></ol><div class="codes">{code("world_behavior_packs.json", BP)}{code("world_resource_packs.json", RP)}</div>' + tip("Other packs in those files? Leave them, and only change the Wasteland entry.")) + band("dark", f'<h2 id="commands">Commands</h2><p>For testing. You need cheats or operator rights.</p>{table(["What", "Command"], cmd)}<p>Other zombies: {", ".join(f"<code>{k}</code>" for k in U.MOBS if k != "tank")}.</p>') + band("pale", '<h2 id="questions">Questions</h2><div class="qa">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in [("Can I use a world I already have?", "One made with Wasteland, yes. New places only appear where nobody has been. In a normal world, new land turns into wasteland for good, so start a new one."), ("My helicopter won’t take off", "Sit in the first seat, put fuel in and fix it if it is broken. Then hold forward."), ("I can’t get in or see the models", "Every player needs the resource pack. On a Bedrock server, set <code>texturepack-required=true</code>."), ("The server throws people out of aircraft", "Java: set <code>allow-flight=true</code> in <code>server.properties</code>."), ("How do I turn off zombies breaking blocks?", "Set the game rule for mob griefing to false."), ("Is there a safe place?", "Yes, but rare. See <a href=\"survivors.html#safe-zones\">safe zones</a>.")]) + "</div>")
def home():
    tile = lambda k, pics, cls: f'<a class="tile {cls}" href="{k}.html"><h2>{PAGES[k][0]}</h2><p>{PAGES[k][2]}</p>{pics}</a>'; m = lambda *n: "".join(img(q, "", q) for q in n); ic = lambda *n: '<span class="ics">' + "".join(icon(q, 64) for q in n) + "</span>"
    quick = [("Make a gun", "make.html#pistol"), ("Build a car", "make.html#buggy"), ("Make steel", "start.html"), ("Fly a helicopter", "controls.html#heli"), ("Get fuel", "items.html#fuel_can"), ("Survive a horde", "zombies.html#hordes"), ("Find traders", "survivors.html#safe-zones"), ("Update my server", "server.html#crafty")]
    return f'<header class="top homepage"><div class="in"><div><h1>Wasteland wiki</h1><p>Every item, gun, zombie and vehicle, straight from the game’s own numbers.</p>{FIND}<p class="quick">{"".join(f"<a href=\"{u}\">{t}</a>" for t, u in quick)}</p></div>{img("city", "Model of a ruined city block with towers and a hospital", lazy=False)}</div></header>' + '<section class="tiles">' + tile("start", ic("scrap", "steel", "gun_bench", "pistol"), "ink") + tile("vehicles", m("muscle", "heli"), "red wide2") + tile("zombies", m("tank", "walker", "screamer"), "earth wide2") + tile("guns", m("gun_rifle"), "pale2") + tile("controls", '<span class="ics"><kbd>Use</kbd><kbd>Jump</kbd><kbd>Sneak</kbd></span>', "pale2") + tile("make", ic("scrap", "steel", "receiver", "smg"), "ink") + tile("items", ic("fuel_can", "engine", "medkit", "ammo_rifle"), "sand2") + tile("world", m("safe_zone"), "ink wide2") + tile("survivors", m("hunter"), "red") + tile("defenses", m("turret"), "earth") + tile("skills", ic("rifle", "scrap", "wheel", "repair_kit"), "sand2") + tile("server", m("airfield"), "pale2 wide2") + "</section>"

# ---------------------------------------------------------------- the frame around them
ED = '<div class="ed" role="group" aria-label="Edition"><button data-ed="bedrock">Bedrock</button><button data-ed="java">Java</button></div>'
FIND = '<div class="find"><input type="search" placeholder="Search the wiki" aria-label="Search the wiki" autocomplete="off"><ul hidden></ul></div>'
def head(k, text, pict=None, extra="", photo=False):
    if photo: s = "../" + pict.split("../")[-1] if ".." in pict else f"../img/{pict}"; return f'<header class="top photo" style="--p:url({s}.webp)"><div class="in"><div><h1>{PAGES[k][0]}</h1>{text}</div></div></header>'
    return f'<header class="top"><div class="in"><div><h1>{PAGES[k][0]}</h1>{text}</div>{extra or img(pict, "", "hero", lazy=False)}</div></header>'
def page(k, body):
    n, _, d = PAGES.get(k, ("Wasteland wiki", "", "Guide to Wasteland for Minecraft Java and Bedrock")); t = "Wasteland wiki" if k == "index" else f"{n} · Wasteland wiki"
    nav = "".join(f'<a href="{q}.html"{" aria-current=page" if q == k else ""}>{icon(i, 24)}{a}</a>' for q, (a, i, _) in PAGES.items()); ks = list(PAGES); i = ks.index(k) if k in PAGES else -1; nxt = ks[(i + 1) % len(ks)]
    foot = f'<footer class="foot"><div class="in">{"" if k == "index" else f"<a class=next href={nxt}.html><small>Next</small>{PAGES[nxt][0]}</a>"}<p><a href="../index.html">Wasteland home</a> <a href="{REPO}">GitHub</a> <a href="../index.html#install">Download</a></p><p>Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft.</p></div></footer>'
    return f"""<!DOCTYPE html>
<html lang="en" data-ed="bedrock">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title>
<meta name="description" content="{esc(d)}. For Minecraft Java and Bedrock."><meta property="og:title" content="{t}"><meta property="og:description" content="{esc(d)}"><meta property="og:image" content="https://cadewardc.github.io/Minecrafty/img/share.jpg">
<link rel="icon" href="../img/icon.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Overpass:wght@400;600;900&display=swap"><link rel="stylesheet" href="wiki.css">
<script>try{{document.documentElement.dataset.ed=localStorage.wlEdition||"bedrock"}}catch{{}}</script>
</head>
<body class="{k}">
<a class="skip" href="#main">Skip to the page</a>
<aside><div class="brand"><a href="index.html"><img class="px" src="../img/icon.png" width="32" height="32" alt="">Wasteland wiki</a><button class="menu" aria-expanded="false" aria-controls="nav">Menu</button></div>{ED}<div id="nav">{"" if k == "index" else FIND}<nav aria-label="Wiki">{nav}</nav></div></aside>
<main id="main">{body}{foot}</main>
<script src="search.js"></script><script src="wiki.js"></script>
</body>
</html>
"""
def index():
    e = [(n, f"{k}.html", i, "Page") for k, (n, i, _) in PAGES.items()] + [(nm(k), url(k), pic(k), "Item") for k in (*ITEMS, "gun_bench", "gunpowder") if k not in SCOPES] + [(g["name"], url(k), k, "Gun") for k, g in GUNS.items()] + [(s["name"], url(k), k, "Scope") for k, s in SCOPES.items()] + [(d["name"], url(k), k, "Defense") for k, d in DEVICES.items()] + [(d["name"], url(k), k, "Aircraft" if k in C.AIR else "Car") for k, d in CARS.items()] + [(m["name"], f"zombies.html#{k}", "rotten_flesh", "Zombie") for k, m in U.MOBS.items()] + [(n, f"world.html#{k}", "crude_oil", "Place") for k, n, *_ in PLACE] + [(t["name"], f"survivors.html#{k}", "scrap", "Trader") for k, t in P.TRADERS.items()] + [(d["name"], f"skills.html#{k}", "repair_kit", "Skill") for k, d in S.SKILLS.items()] + [("Loot: " + n, f"world.html#loot-{k}", "crude_oil", "Loot") for k, n in KIND.items()]
    e += [("How to make: " + nm(k), f"make.html#{k}", pic(k), "Guide") for k in (*GUNS, *SCOPES, *DEVICES, *CARS)]
    e += [(n, u, i, "Topic") for n, u, i in (("Hordes", "zombies.html#hordes", "rotten_flesh"), ("Night, after dark", "zombies.html#night", "rotten_flesh"), ("Dying, death", "skills.html", "medkit"), ("Sneak, stealth", "skills.html#stealth", "sneak"), ("Heal a friend", "skills.html#medic", "medkit"), ("Mining, dig faster", "skills.html#digging", "pick"), ("Flying, take off, land", "controls.html#heli", "heli"), ("Planes", "controls.html#plane", "plane"), ("Air drops", "survivors.html#air-drops", "ammo_rifle"), ("Hunter helicopter", "survivors.html#hunter", "rotor"), ("Safe zones", "survivors.html#safe-zones", "medkit"), ("Sell items, money", "survivors.html#sell", "scrap"), ("Crafty, update a server", "server.html#crafty", "gun_bench"), ("Commands, cheats, kits", "server.html#commands", "gun_bench"), ("Downloads", "server.html#downloads", "gun_bench"), ("Salvage", "items.html#salvage", "minecart"), ("Repair a vehicle", "vehicles.html#repair", "repair_kit"), ("Reload, aim, fire", "controls.html#guns", "rifle"), ("Raiders", "survivors.html#air-drops", "rifle"))]
    return "const SEARCH=" + json.dumps(e, ensure_ascii=False, separators=(",", ":")) + ";\n"

if __name__ == "__main__":
    w = lambda n, t: open(f"{OUT}/{n}", "w", encoding="utf8", newline="\n").write(t)
    for k in ("index", *PAGES): w(k + ".html", page(k, home() if k == "index" else globals()[{"items": "items"}.get(k, k)]()))
    w("search.js", index())
    for f in ("wiki.css", "wiki.js"): w(f, open(f"{H}/{f}", encoding="utf8").read())
    # every link must lead somewhere
    ids = {f: set(re.findall(r'\bid="?([\w-]+)', open(f"{OUT}/{f}", encoding="utf8").read())) for f in os.listdir(OUT) if f.endswith(".html")}; bad = []; used = json.loads(index()[13:-2])
    for f in ids:
        t = open(f"{OUT}/{f}", encoding="utf8").read()
        for u in [*re.findall(r'(?:href|src)="?([^" >]+)', t), *re.findall(r"--p:url\(([^)]+)", t), *(e[1] for e in used)]:
            if u.startswith("http"): continue
            a, _, b = u.partition("#"); a = a or f
            if not os.path.exists(os.path.join(OUT, a)) or (b and a in ids and b not in ids[a]): bad.append(f"{f}: {u}")
    if bad: sys.exit("broken links:\n" + "\n".join(sorted(set(bad))))
    print(len(ids), "pages,", len(used), "things to search for, no broken links")
