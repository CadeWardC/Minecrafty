"""Java guns: right-click aims, left-click fires, F reloads. Called by build_java.py, which passes its helpers."""
import json
import numpy as np
import guns
import gear
from guns import GUNS, SCOPES, PARTS, SPECIAL, SLOTS, UNSEEN, NOISE, HEARD, RAILS, looks, variants, vid, stats, effects, fit_code
from java_skills import TAIL, scale
from PIL import Image, ImageDraw

def build(B):
    w, fn, T, J, DP, RP, OV, pred, arg = (B[k] for k in ("w", "fn", "T", "J", "DP", "RP", "OV", "pred", "arg"))
    ammos = list(dict.fromkeys(d["ammo"] for d in GUNS.values())) + [d["item"] for d in SPECIAL.values()]
    HELD, LET_GO = 5, 12      # ticks until right-click counts as held down, and until it counts as let go
    V = "wl.v"; ISGUN = "*[minecraft:custom_data~{gun:{}}]"

    # ---- numbers go into storage as whole numbers (x100) and are looked up by gun and scope ----
    table = {}; OWN = ("", "rocket", "spin", "flame", "rail")
    for g, s in variants():
        d = stats(g, s); m = 2 / d["zoom"] - 1
        table.setdefault(g, {})[s] = dict(name=d["name"], ammo=d["ammo"], sound=g, mag=d["mag"], dmg=int(d["damage"] * 100), delay=d["delay"], auto=int(d["auto"]), reload=d["reload"], shells=int(d["shells"]), pellets=d["pellets"], pierce=d["pierce"],
            hip=round(d["hip"] * 100), aim=round(d["aim"] * 100), rng=d["range"], rng_aim=d["range_aim"], rec=round(d["recoil"] * 100), rec_aim=round(d["recoil_aim"] * 100), noise=NOISE[g], sniper=int(s in guns.GLASS), overlay={"scope": 1, "compact": 2, "sniper4": 3}.get(s, 0), own=OWN.index(d["own"]),
            slow=0.0 if s in guns.GLASS else round(max(m, 0.02) - 1, 2), type="pellet" if d["pellets"] > 1 else "bullet")
    NUM = ["mag", "dmg", "delay", "auto", "reload", "shells", "pellets", "pierce", "hip", "aim", "rng", "rng_aim", "rec", "rec_aim", "noise", "sniper", "overlay", "own"]
    OBJ = ["hold", "cd", "rl", "aim", "aimt", "slot", "on", "hud", "over", "gl", "loud", "th", "pid", "nolamp", "steady", "spin", "up", "eye", "auto", "burst", "rf", "rk", "back", "q", "tap", "shot", "was", "held", "rmbt", *(f"m_{g}" for g in guns.SWITCH)]
    fn("gun/load", "\n".join(f"scoreboard objectives add wl.{o} dummy" for o in OBJ) + f"\nscoreboard objectives add wl.knifed minecraft.custom:minecraft.damage_dealt\nscoreboard objectives add wl.rmb minecraft.used:minecraft.warped_fungus_on_a_stick\nscoreboard players set #2 {V} 2\nscoreboard players set #4 {V} 4\nscoreboard players set #100 {V} 100\ndata modify storage wl:guns all set value {J(table)}\ndata modify storage wl:guns fit set value {J({g: {k: 1 for k, p in {**{s: dict(fits=[q for q in GUNS if s in GUNS[q][chr(115) + "copes"]]) for s in SCOPES}, **PARTS}.items() if g in p["fits"]} for g in GUNS})}")

    # ---- every tick, every player ----
    fn("gun/tick", "\n".join(f"scoreboard players add @a wl.{o} 0" for o in ("hold", "aim", "on", "up", "eye", "auto", "rf", "back", "q")) + f"""
    scoreboard players remove @a[scores={{wl.cd=1..}}] wl.cd 1
    scoreboard players remove @a[scores={{wl.hold=1..}}] wl.hold 1
    scoreboard players remove @a[scores={{wl.loud=1..}}] wl.loud 1
    scoreboard players remove @a[scores={{wl.th=1..}}] wl.th 1
    scoreboard players remove @a[scores={{wl.tap=1..}}] wl.tap 1
    scoreboard players remove @a[scores={{wl.shot=1..}}] wl.shot 1
    execute as @a[scores={{wl.gl=1..}}] at @s run function wl:gun/next_grenade
    execute as @a unless score @s wl.pid matches 1.. run function wl:gun/number
    scoreboard players add #even {V} 1
    execute if score #even {V} matches 2.. run scoreboard players set #even {V} 0
    execute if score #even {V} matches 0 as @e[type=minecraft:marker,tag=wl.glow] at @s run function wl:gun/glow_age
    execute as @a at @s if items entity @s weapon.offhand {ISGUN} run function wl:gun/f_key
    execute as @a at @s if items entity @s weapon.mainhand {ISGUN} run function wl:gun/held
    execute as @a[scores={{wl.on=1}}] unless items entity @s weapon.mainhand {ISGUN} run function wl:gun/put_away
    """)
    fn("gun/held", f"""
    scoreboard players set @s wl.on 1
    scoreboard players set @s wl.knifed 0
    # a gun from before 0.10 knows nothing about hitting
    execute unless items entity @s weapon.mainhand *[minecraft:piercing_weapon] run function wl:gun/renew
    execute if items entity @s weapon.mainhand minecraft:warped_fungus_on_a_stick run function wl:gun/held_down
    execute if score @s wl.aim matches 1 run function wl:gun/check_slot
    execute if score @s wl.aim matches 0 if score @s wl.auto matches 1 run function wl:gun/check_slot
    execute if score @s wl.aim matches 0 if score @s wl.rl matches 1.. run function wl:gun/check_slot
    execute if score @s wl.aim matches 0 unless score @s wl.rl matches 1.. if score @s wl.aimt matches 1.. run function wl:gun/check_slot
    execute if score @s wl.aim matches 1 run scoreboard players add @s wl.steady 1
    scoreboard players operation #aiming {V} = @s wl.eye
    execute unless score @s wl.aim = #aiming {V} run function wl:gun/aim_change
    execute if score @s wl.aim matches 1 if score @s wl.up matches ..{guns.RAISE - 1} if score @s wl.rf matches 0 run function wl:gun/raise
    execute if score @s wl.aim matches 0 if score @s wl.up matches 1.. run function wl:gun/lower
    execute if score @s wl.up matches 0 if score @s wl.rf matches 0 if items entity @s weapon.mainhand *[minecraft:custom_model_data] run function wl:gun/down
    execute if score @s wl.rl matches 1.. run function wl:gun/reload_tick
    execute if score @s wl.up matches 0 if score @s wl.rl matches 1.. run function wl:gun/frame
    execute if score @s wl.rf matches 1.. unless score @s wl.rl matches 1.. run function wl:gun/frame_back
    execute if score @s wl.q matches 1 unless score @s wl.cd matches 1.. at @s run function wl:gun/queued
    execute if score @s wl.auto matches 1 run function wl:gun/auto
    execute if score @s wl.aimt matches 1.. if score @s wl.hold matches 0 run function wl:gun/release
    execute if score #even {V} matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{{gun:{{rail:"flashlight"}}}}] unless score @s wl.nolamp matches 1 run function wl:gun/torch
    execute if score #even {V} matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{{gun:{{rail:"laser"}}}}] run function wl:gun/laser
    scoreboard players remove @s wl.hud 1
    execute unless score @s wl.hud matches 1.. run function wl:gun/hud_refresh
    """)
    fn("gun/save_slot", "execute store result score @s wl.slot run data get entity @s SelectedItemSlot")
    fn("gun/check_slot", f"""
    # another hotbar slot was picked: stop aiming and reloading
    execute store result score #slot {V} run data get entity @s SelectedItemSlot
    execute unless score #slot {V} = @s wl.slot run function wl:gun/stop
    """)
    fn("gun/stop", """
    scoreboard players set @s wl.rl 0
    scoreboard players set @s wl.aimt 0
    scoreboard players set @s wl.hud 0
    scoreboard players set @s wl.up 0
    scoreboard players set @s wl.eye 0
    scoreboard players set @s wl.auto 0
    scoreboard players set @s wl.rf 0
    scoreboard players set @s wl.back 0
    scoreboard players set @s wl.q 0
    execute if score @s wl.aim matches 1 run function wl:gun/aim_off
    """)
    # reloading, step by step: 1 to 4 turns the gun, 5 to 9 takes out what is in it, and the same back. See look()
    fn("gun/frame", f"""
    scoreboard players operation #was {V} = @s wl.rf
    execute unless score @s wl.rk matches 1 run scoreboard players add @s wl.rf 1
    execute unless score @s wl.rk matches 1 if score @s wl.rf matches 10.. run scoreboard players set @s wl.rf 9
    execute unless score @s wl.rk matches 1 if score @s wl.rf > @s wl.rl run scoreboard players operation @s wl.rf = @s wl.rl
    # a shell comes up from below, again for every round
    execute if score @s wl.rk matches 1 if score #was {V} matches ..3 run scoreboard players add @s wl.rf 1
    execute if score @s wl.rk matches 1 if score #was {V} matches 4.. run scoreboard players operation @s wl.rf = @s wl.rl
    execute if score @s wl.rk matches 1 if score #was {V} matches 4.. run scoreboard players operation @s wl.rf /= #2 {V}
    execute if score @s wl.rk matches 1 if score #was {V} matches 4.. run scoreboard players add @s wl.rf 4
    execute if score @s wl.rk matches 1 if score @s wl.rf matches 10.. run scoreboard players set @s wl.rf 9
    execute if score @s wl.rf = #was {V} run return 0
    function wl:gun/frame_show
    """)
    fn("gun/frame_show", f"""
    scoreboard players set #n {V} {FRAMES}
    scoreboard players operation #n {V} += @s wl.rf
    execute store result storage wl:gun u.n int 1 run scoreboard players get #n {V}
    function wl:gun/show_up with storage wl:gun u
    """)
    fn("gun/frame_back", """
    execute if score @s wl.rf matches 5.. run scoreboard players set @s wl.rf 5
    scoreboard players remove @s wl.rf 1
    execute if score @s wl.rf matches 0 run return run function wl:gun/down
    function wl:gun/frame_show
    """)
    # a press that came a moment too early
    fn("gun/queued", "scoreboard players set @s wl.q 0\nfunction wl:gun/read\nfunction wl:gun/try_fire")
    # no longer reloading: back up to the eyes if it was there
    fn("gun/reload_end", "scoreboard players set @s wl.rl 0\nexecute if score @s wl.back matches 1 run scoreboard players set @s wl.eye 1\nscoreboard players set @s wl.back 0")
    fn("gun/reload_use", f"scoreboard players operation #was {V} = @s wl.back\nscoreboard players set @s wl.back 1\nexecute if score #was {V} matches 1 run scoreboard players set @s wl.back 0")
    fn("gun/put_away", """
    scoreboard players set @s wl.on 0
    scoreboard players set @s wl.rmbt 0
    function wl:gun/stop
    title @s actionbar ""
    """)

    # ---- aiming: slowing the player narrows the view, which is the only zoom a pack can control ----
    fn("gun/aim_change", f"""
    execute if score #aiming {V} matches 0 run return run function wl:gun/aim_off
    scoreboard players set @s wl.aim 1
    scoreboard players set @s wl.steady 0
    function wl:gun/save_slot
    function wl:gun/read
    function wl:gun/zoom with storage wl:gun s
    """)
    # the gun comes up to the eyes in a few steps: a number on the item says how far, see look(). The scope picture follows once it is up
    fn("gun/raise", f"""
    scoreboard players add @s wl.up 1
    execute store result storage wl:gun u.n int 1 run scoreboard players get @s wl.up
    function wl:gun/show_up with storage wl:gun u
    execute unless score @s wl.up matches {guns.RAISE} run return 0
    function wl:gun/read
    execute if score #overlay {V} matches 1 run function wl:gun/overlay
    execute if score #overlay {V} matches 2 run function wl:gun/overlay_compact
    execute if score #overlay {V} matches 3 run function wl:gun/overlay_sniper4
    """)
    fn("gun/lower", """
    scoreboard players remove @s wl.up 1
    execute if score @s wl.up matches 0 run return run function wl:gun/down
    execute store result storage wl:gun u.n int 1 run scoreboard players get @s wl.up
    function wl:gun/show_up with storage wl:gun u
    """)
    for root, key in (("", "function"), (OV + "/", "type")):
        for f, m, c in (("show_up", "$", '"minecraft:custom_model_data":{"floats":[$(n)]}'), ("down", "", '"!minecraft:custom_model_data":{}')):
            w(DP, f"{root}data/wl/function/gun/{f}.mcfunction", f'{m}item modify entity @s weapon.mainhand {{"{key}":"minecraft:set_components","components":{{{c}}}}}\n')
    fn("gun/zoom", "attribute @s minecraft:movement_speed modifier remove wl:aim\n$attribute @s minecraft:movement_speed modifier add wl:aim $(slow) add_multiplied_total")
    over = lambda c: '{"text":"\\uE000\\uE001\\u' + c + '\\uE001\\uE000","font":"wl:scope","shadow_color":0}'
    for f, c in (("overlay", "E002"), ("overlay_compact", "E003"), ("overlay_sniper4", "E004")): fn(f"gun/{f}", f"scoreboard players set @s wl.over 1\ntitle @s times 0 72000 0\ntitle @s title {over(c)}")
    fn("gun/aim_off", """
    scoreboard players set @s wl.aim 0
    attribute @s minecraft:movement_speed modifier remove wl:aim
    execute unless score @s wl.over matches 1 run return 0
    scoreboard players set @s wl.over 0
    title @s clear
    title @s reset
    """)

    # ---- reading and writing the gun in hand ----
    fn("gun/read", """
    data modify storage wl:gun h set from entity @s SelectedItem.components."minecraft:custom_data".gun
    function wl:gun/upgrade
    """)
    fn("gun/upgrade", """
    # guns from before 0.7 know nothing about accessories, and those from before 0.8 only a silencer and a bigger magazine
    execute unless data storage wl:gun h.rail run data merge storage wl:gun {h:{rail:"none",kind:"none"}}
    execute unless data storage wl:gun h.mz run function wl:gun/older
    function wl:gun/numbers
    """)
    empty = 'mz:"none",mg:"none",tr:"none",ch:"none"'
    fn("gun/older", f"""
    data merge storage wl:gun {{h:{{{empty}}}}}
    execute if data storage wl:gun h{{sil:1}} run data modify storage wl:gun h.mz set value "silencer"
    execute if data storage wl:gun h{{sil:1b}} run data modify storage wl:gun h.mz set value "silencer"
    execute if data storage wl:gun h{{big:1}} run data modify storage wl:gun h.mg set value "ext_mag"
    execute if data storage wl:gun h{{big:1b}} run data modify storage wl:gun h.mg set value "ext_mag"
    """)
    # looks up what the gun does and what its parts change
    field = {**{s: "scope" for s in SCOPES}, **{k: SLOTS[d["slot"]] for k, d in PARTS.items()}}; does = {k: effects(k) for k in PARTS}
    fn("gun/numbers", f"""
    function wl:gun/lookup with storage wl:gun h
    data modify storage wl:gun s.tag set value ""
    scoreboard players set #slow {V} 0
    execute store result score #ammo {V} run data get storage wl:gun h.ammo
    """ + "\n".join(f"execute store result score #{n} {V} run data get storage wl:gun s.{n}" for n in NUM) + "\n" + "\n".join(f'execute if data storage wl:gun h{{{field[k]}:"{k}"}} run function wl:gun/part_{k}' for k in PARTS if does[k] or "slow" in PARTS[k]) + f"""
    scoreboard players set #kind {V} 0
    """ + "\n".join(f'execute if data storage wl:gun h{{kind:"{k}"}} run function wl:gun/kind_{k}' for k in SPECIAL) + f"""
    # a flamethrower burns like Fire Rounds, a railgun goes through shields like Piercing Rounds
    execute if score #own {V} matches 3 run scoreboard players set #kind {V} 1
    execute if score #own {V} matches 4 run scoreboard players set #kind {V} 3
    """)
    short = dict(damage="dmg", range="rng", range_aim="rng_aim", recoil="rec", recoil_aim="rec_aim")
    for k in PARTS:
        # delays are small numbers: rounded, not cut off
        lines = [f"scoreboard players set #w {V} {round(f * 100)}\nscoreboard players operation #{short.get(q, q)} {V} *= #w {V}\n" + (f"scoreboard players add #{q} {V} 50\n" if q in ("delay", "reload") else "") + f"scoreboard players operation #{short.get(q, q)} {V} /= #100 {V}" for q, f in does[k].items()]
        if k == "silencer": lines.append('data modify storage wl:gun s.sound set value "silenced"')
        if "slow" in PARTS[k]: lines.append(f"scoreboard players set #slow {V} {PARTS[k]['slow']}")
        if lines: fn(f"gun/part_{k}", "\n".join(lines))
    for i, (k, d) in enumerate(SPECIAL.items(), 1): fn(f"gun/kind_{k}", f"""
    scoreboard players set #kind {V} {i}
    data modify storage wl:gun s.ammo set value "{d['item']}"
    data modify storage wl:gun s.tag set value "  {d['short']}"
    """ + (f"scoreboard players add #pierce {V} {d['pierce']}" if "pierce" in d else ""))
    fn("gun/number", f"scoreboard players add #people {V} 1\nscoreboard players operation @s wl.pid = #people {V}")
    fn("gun/lookup", "$data modify storage wl:gun s set from storage wl:guns all.$(id).$(scope)")
    tag = '{gun:{ammo:$(ammo),kind:"$(kind)"}}'
    fn("gun/write", f"execute store result storage wl:gun h.ammo int 1 run scoreboard players get #ammo {V}\nfunction wl:gun/write_ammo with storage wl:gun h")
    for root, key in (("", "function"), (OV + "/", "type")): w(DP, f"{root}data/wl/function/gun/write_ammo.mcfunction", f'$item modify entity @s weapon.mainhand {{"{key}":"minecraft:set_custom_data","tag":{tag}}}\n')
    fn("gun/count_ammo", f"scoreboard players set #left_ammo {V} 0\n" + "\n".join(f'execute if data storage wl:gun s{{ammo:"{a}"}} store result score #left_ammo {V} run clear @s {pred(a)} 0' for a in ammos))
    fn("gun/take_ammo", "\n".join(f'$execute if data storage wl:gun s{{ammo:"{a}"}} run clear @s {pred(a)} $(n)' for a in ammos))

    # ---- right-click aims: this advancement fires every tick while it is held ----
    w(DP, "data/wl/advancement/use_gun.json", {"criteria": {"use": {"trigger": "minecraft:using_item", "conditions": {"item": {"predicates": {"minecraft:custom_data": {"gun": {}}}}}}}, "rewards": {"function": "wl:gun/use"}})
    fn("gun/use", f"""
    advancement revoke @s only wl:use_gun
    scoreboard players operation #was {V} = @s wl.hold
    scoreboard players set @s wl.hold 2
    execute unless items entity @s weapon.mainhand {ISGUN} run return 0
    function wl:gun/read
    execute if score #sniper {V} matches 1 run return run function wl:gun/scoping
    # a new press: up to the eyes, or down again. An empty gun loads first
    execute if score #was {V} matches 1.. run return run function wl:gun/holding
    scoreboard players set @s wl.held 0
    function wl:gun/press
    """)
    both = lambda s: f"execute if score @s wl.{s} matches 1.. if score #auto {V} matches 1 if score #own {V} matches 0 if predicate wl:sneaking run return run function wl:gun/mode_next"
    fn("gun/press", f"""
    scoreboard players operation @s wl.was = @s wl.eye
    {both("shot")}
    execute if score #auto {V} matches 1 if score #own {V} matches 0 if predicate wl:sneaking run function wl:gun/ready
    execute if score @s wl.rl matches 1.. run return run function wl:gun/reload_use
    execute if score #ammo {V} matches ..0 unless score @s wl.rl matches 1.. at @s run function wl:gun/hud
    execute if score #ammo {V} matches ..0 unless score @s wl.rl matches 1.. if score #left_ammo {V} matches 1.. at @s run return run function wl:gun/reload_start
    function wl:gun/save_slot
    execute if score @s wl.eye matches 1 run return run scoreboard players set @s wl.eye 0
    scoreboard players set @s wl.eye 1
    """)
    # left-click has to get through right away, see below
    fn("gun/ready", f"scoreboard players set @s wl.tap {guns.CHORD[0]}\nexecute if items entity @s weapon.mainhand minecraft:music_disc_5 run function wl:gun/to_stick")
    # Whoever holds right-click is busy using the gun, and the game throws away every left-click until they let go. So after a moment
    # the gun turns into something that can't be held in use, a fungus on a stick: it looks and works the same, and left-click gets through.
    # The game counts how often that is used, every 4 ticks while the button is down. When the counting stops it is a normal gun again
    fn("gun/holding", f"scoreboard players add @s wl.held 1\nexecute if score @s wl.held matches {HELD} run function wl:gun/to_stick")
    for root, key in (("", "function"), (OV + "/", "type")):
        for f, item in (("to_stick", "warped_fungus_on_a_stick"), ("to_gun", "music_disc_5")): w(DP, f"{root}data/wl/function/gun/{f}.mcfunction", f'scoreboard players set @s wl.rmb 0\nscoreboard players set @s wl.rmbt {LET_GO}\nscoreboard players set @s wl.held 0\nitem modify entity @s weapon.mainhand {{"{key}":"minecraft:set_item","item":"minecraft:{item}"}}\n')
    fn("gun/held_down", f"""
    scoreboard players remove @s[scores={{wl.rmbt=1..}}] wl.rmbt 1
    # nothing for a while and then something again: that is a new press
    execute if score @s wl.rmb matches 1.. unless score @s wl.rmbt matches {LET_GO - 7}.. run function wl:gun/press_again
    execute if score @s wl.rmb matches 1.. run scoreboard players set @s wl.rmbt {LET_GO}
    scoreboard players set @s wl.rmb 0
    execute unless score @s wl.rmbt matches 1.. run function wl:gun/to_gun
    """)
    fn("gun/press_again", "function wl:gun/read\nfunction wl:gun/press")
    # ---- guns that keep firing do it in three ways, see guns.MODES. Everybody has their own choice for each kind of gun ----
    fn("gun/mode_get", f"scoreboard players set #mode {V} 0\n" + "\n".join(f'execute if data storage wl:gun h{{id:"{g}"}} if score @s wl.m_{g} matches 1.. run scoreboard players operation #mode {V} = @s wl.m_{g}' for g in guns.SWITCH))
    fn("gun/mode_next", f"""
    # aim and fire at once while sneaking: the gun fires another way, and is where it was before
    scoreboard players operation @s wl.eye = @s wl.was
    scoreboard players set @s wl.tap 0
    scoreboard players set @s wl.shot 0
    scoreboard players set @s wl.auto 0
    function wl:gun/mode_get
    scoreboard players add #mode {V} 1
    execute if score #mode {V} matches {len(guns.MODES)}.. run scoreboard players set #mode {V} 0
    """ + "\n".join(f'execute if data storage wl:gun h{{id:"{g}"}} run scoreboard players operation @s wl.m_{g} = #mode {V}' for g in guns.SWITCH) + """
    execute at @s run playsound wl:dry player @s ~ ~ ~ .7 1.3
    function wl:gun/hud
    """)
    # ---- left-click fires: the game calls this once for every hit, see guns.trigger() ----
    w(DP, "data/wl/enchantment/trigger.json", {"anvil_cost": 1, "description": "Trigger", "effects": {"minecraft:post_piercing_attack": [{"effect": {"type": "minecraft:run_function", "function": "wl:gun/hit"}}]}, "max_cost": {"base": 99, "per_level_above_first": 0}, "max_level": 1, "min_cost": {"base": 99, "per_level_above_first": 0}, "slots": ["mainhand"], "supported_items": [], "weight": 1})
    fn("gun/hit", f"""
    execute unless items entity @s weapon.mainhand {ISGUN} run return 0
    function wl:gun/read
    # empty with a bayonet: a stab that hit something is only a stab
    execute if score #ammo {V} matches ..0 if data storage wl:gun h{{mz:"bayonet"}} if score @s wl.knifed matches 1.. run return run scoreboard players set @s wl.knifed 0
    {both("tap")}
    execute if predicate wl:sneaking run scoreboard players set @s wl.shot {guns.CHORD[1]}
    execute if score #auto {V} matches 0 at @s run return run function wl:gun/try_fire
    function wl:gun/mode_get
    execute if score #mode {V} matches 2 at @s run return run function wl:gun/try_single
    # a burst ends by itself. Guns that keep firing: one hit starts them, the next one stops them
    execute if score #mode {V} matches 1 if score @s wl.auto matches 1 run return 0
    execute if score #mode {V} matches 1 if score @s wl.cd matches 1.. run return 0
    execute if score @s wl.auto matches 1 run return run scoreboard players set @s wl.auto 0
    execute if score #ammo {V} matches ..0 at @s run return run function wl:gun/try_fire
    function wl:gun/save_slot
    scoreboard players set @s wl.auto 1
    scoreboard players set @s wl.burst 0
    execute if score #mode {V} matches 1 run scoreboard players set @s wl.burst {guns.BURST["shots"]}
    scoreboard players set @s wl.spin 0
    execute if score #own {V} matches 2 unless score @s wl.rl matches 1.. at @s run playsound wl:spin player @a ~ ~ ~ 1.5
    execute unless score #own {V} matches 2 at @s run function wl:gun/auto
    """)
    fn("gun/auto", f"""
    execute if score @s wl.spin matches ..{guns.SPIN} run scoreboard players add @s wl.spin 1
    execute if score @s wl.cd matches 1.. run return 0
    function wl:gun/read
    execute if score #auto {V} matches 0 run return run scoreboard players set @s wl.auto 0
    execute if score #own {V} matches 2 unless score @s wl.spin matches {guns.SPIN}.. run return 0
    function wl:gun/try_fire
    execute if score @s wl.auto matches 1 if score @s wl.burst matches 1.. run function wl:gun/burst
    """)
    fn("gun/burst", f"""
    scoreboard players remove @s wl.burst 1
    execute if score @s wl.burst matches 1.. run return 0
    scoreboard players set @s wl.auto 0
    scoreboard players add @s wl.cd {guns.BURST["rest"]}
    """)
    # one shot, and a press that comes a moment too early still counts
    fn("gun/try_single", f"scoreboard players set #auto {V} 0\nfunction wl:gun/try_fire")
    for root, key in (("", "function"), (OV + "/", "type")):
        for m in ("none", "bayonet"): w(DP, f"{root}data/wl/function/gun/renew_{m}.mcfunction", f'item modify entity @s weapon.mainhand {{"{key}":"minecraft:set_components","components":{J(guns.trigger(m))}}}\n')
    fn("gun/renew", """
    execute if items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{mz:"bayonet"}}] run return run function wl:gun/renew_bayonet
    function wl:gun/renew_none
    """)
    # the strongest scopes: hold right-click to look through it, let go to fire
    fn("gun/scoping", f"""
    execute if score @s wl.rl matches 1.. run return 0
    execute unless score @s wl.aimt matches 1.. run function wl:gun/save_slot
    scoreboard players add @s wl.aimt 1
    """)
    fn("gun/release", """
    function wl:gun/read
    function wl:gun/try_fire
    scoreboard players set @s wl.aimt 0
    """)
    fn("gun/try_fire", f"""
    # empty: whatever was hit, the gun reloads, also right after its last shot
    execute if score #ammo {V} matches ..0 if score @s wl.rl matches 1.. run return 0
    execute if score #ammo {V} matches ..0 run return run function wl:gun/dry
    execute if score @s wl.cd matches 1..{guns.EARLY} if score #auto {V} matches 0 run scoreboard players set @s wl.q 1
    execute if score @s wl.cd matches 1.. run return 0
    scoreboard players set @s wl.q 0
    # there is something in it, so it fires, also in the middle of a reload
    execute if score @s wl.rl matches 1.. run function wl:gun/reload_end
    execute if score #own {V} matches 1 run return run function wl:gun/rocket
    function wl:gun/fire with storage wl:gun s
    """)
    fn("gun/rocket", f"""
    scoreboard players operation @s wl.cd = #delay {V}
    scoreboard players remove #ammo {V} 1
    function wl:gun/write
    playsound wl:rocket player @a ~ ~ ~ 3
    function wl:bomb/go_missile
    execute anchored eyes positioned ^ ^-.1 ^-1.2 run particle minecraft:campfire_cosy_smoke ~ ~ ~ .15 .15 .15 .02 6
    data modify storage wl:gun r set value {{y:0.0d,p:-4.0d}}
    function wl:gun/recoil with storage wl:gun r
    function wl:gun/hud
    """)
    fn("gun/dry", """
    scoreboard players set @s wl.cd 8
    scoreboard players set @s wl.auto 0
    playsound wl:dry player @a ~ ~ ~ .6
    function wl:gun/reload_start
    """)
    fn("gun/fire", f"""
    scoreboard players operation @s wl.cd = #delay {V}
    scoreboard players remove #ammo {V} 1
    function wl:gun/write
    $playsound wl:$(sound) player @a ~ ~ ~ 3
    # aimed shots use the aimed numbers. A sniper scope needs a moment to settle
    scoreboard players set #aimed {V} 0
    execute if score #sniper {V} matches 0 if score @s wl.aim matches 1 if score @s wl.steady >= #slow {V} run scoreboard players set #aimed {V} 1
    execute if score #sniper {V} matches 1 if score @s wl.aimt matches 6.. run scoreboard players set #aimed {V} 1
    execute if score #aimed {V} matches 1 run scoreboard players operation #hip {V} = #aim {V}
    execute if score #aimed {V} matches 1 run scoreboard players operation #rng {V} = #rng_aim {V}
    execute if score #aimed {V} matches 1 run scoreboard players operation #rec {V} = #rec_aim {V}
    function wl:skill/aim
    scoreboard players set #gx {V} 0
    scoreboard players set #sly_paid {V} 0
    # the ray moves in half blocks up to twice the range; damage is halved past the first half
    scoreboard players operation #far {V} = #rng {V}
    scoreboard players operation #far {V} *= #2 {V}
    scoreboard players operation #steps {V} = #rng {V}
    scoreboard players operation #steps {V} *= #4 {V}
    scoreboard players set #hitmark {V} 0
    tag @s add wl.shooter
    execute anchored eyes positioned ^-.3 ^-.25 ^1.1 run particle minecraft:smoke ~ ~ ~ .03 .03 .03 .01 3
    execute anchored eyes positioned ^ ^ ^ run function wl:gun/pellet
    tag @s remove wl.shooter
    execute if score #hitmark {V} matches 1 run playsound wl:hit player @s ~ ~ ~ .5 1
    execute if score #hitmark {V} matches 2 run playsound wl:hit player @s ~ ~ ~ .7 1.25
    execute if score #gx {V} matches 1.. run function wl:skill/shot
    # recoil
    execute store result score #ry {V} run random value -40..40
    scoreboard players operation #ry {V} *= #rec {V}
    execute store result storage wl:gun r.y double 0.0001 run scoreboard players get #ry {V}
    execute store result storage wl:gun r.p double -0.01 run scoreboard players get #rec {V}
    function wl:gun/recoil with storage wl:gun r
    execute unless score @s wl.loud matches 1.. run function wl:gun/noise
    function wl:gun/hud
    """)
    # a shot is heard: a few zombies that are not after anybody come to look
    fn("gun/noise", f"""
    scoreboard players set @s wl.loud {HEARD['every']}
    execute if entity @s[gamemode=creative] run return 0
    execute if entity @s[tag=wl.safe] run return 0
    execute store result storage wl:gun n.r int 1 run scoreboard players get #noise {V}
    tag @s add wl.hunted
    function wl:gun/heard with storage wl:gun n
    tag @s remove wl.hunted
    """)
    fn("gun/heard", f"$execute as @e[type=#wl:diggers,tag=wl.z,tag=!wl.asleep,distance=..$(r),scores={{wl.chase=..0}},limit={HEARD['most']},sort=nearest] at @s run function wl:horde/hunt")
    fn("gun/recoil", "$rotate @s ~$(y) ~$(p)\nexecute if score @s wl.slw matches 1 run function wl:gun/slow_kick")
    fn("gun/pellet", f"""
    # two dice each way, so most bullets land near the middle
    execute store result score #ry {V} run random value -50..50
    execute store result score #d {V} run random value -50..50
    scoreboard players operation #ry {V} += #d {V}
    scoreboard players operation #ry {V} *= #hip {V}
    execute store result storage wl:gun r.y double 0.0001 run scoreboard players get #ry {V}
    execute store result score #ry {V} run random value -50..50
    execute store result score #d {V} run random value -50..50
    scoreboard players operation #ry {V} += #d {V}
    scoreboard players operation #ry {V} *= #hip {V}
    execute store result storage wl:gun r.p double 0.0001 run scoreboard players get #ry {V}
    scoreboard players operation #left {V} = #steps {V}
    scoreboard players operation #bodies {V} = #pierce {V}
    function wl:gun/ray with storage wl:gun r
    tag @e[tag=wl.hit] remove wl.hit
    scoreboard players remove #pellets {V} 1
    execute if score #pellets {V} matches 1.. run function wl:gun/pellet
    """)
    fn("gun/ray", "$execute rotated ~$(y) ~$(p) run function wl:gun/step")
    box = "positioned ~-.99 ~-.99 ~-.99"
    fn("gun/step", f"""
    execute unless block ~ ~ ~ #wl:bullet_pass run return run function wl:gun/hit_block
    execute {box} as @e[type=!minecraft:player,type=!#wl:bullet_ignore,tag=!wl.hit,dx=0,dy=0,dz=0] positioned ~.99 ~.99 ~.99 if entity @s[dx=0,dy=0,dz=0] run function wl:gun/hit_mob
    execute if score #bodies {V} matches ..0 run return 0
    scoreboard players remove #left {V} 1
    scoreboard players operation #d {V} = #left {V}
    scoreboard players operation #d {V} %= #4 {V}
    execute if score #d {V} matches 0 unless score #own {V} matches 3.. run particle minecraft:crit ~ ~-.08 ~ 0 0 0 0 1
    execute if score #own {V} matches 3 run particle minecraft:flame ~ ~-.25 ~ .12 .12 .12 .015 2
    execute if score #own {V} matches 4 run particle minecraft:electric_spark ~ ~-.12 ~ 0 0 0 0 2
    execute if score #left {V} matches 1.. positioned ^ ^ ^.5 run function wl:gun/step
    """)
    fn("gun/hit_block", "particle minecraft:smoke ^ ^ ^-.4 .05 .05 .05 .01 3\nparticle minecraft:crit ^ ^ ^-.4 .05 .05 .05 .1 3\nplaysound minecraft:block.stone.hit block @a ~ ~ ~ .5 1.6")
    fn("gun/hit_mob", f"""
    # only living, not yet dead things
    execute if score #bodies {V} matches ..0 run return 0
    execute unless data entity @s {{DeathTime:0s}} run return 0
    tag @s add wl.hit
    scoreboard players set #blocked {V} 0
    execute if entity @s[tag=wl.riot] unless score #kind {V} matches 3 run function wl:mob/shield_shot
    execute if score #blocked {V} matches 1 if score #kind {V} matches 2 run function wl:mob/shock
    execute if score #blocked {V} matches 1 run return run scoreboard players set #bodies {V} 0
    scoreboard players remove #bodies {V} 1
    scoreboard players operation #d {V} = #dmg {V}
    execute if score #left {V} <= #far {V} run scoreboard players operation #d {V} /= #2 {V}
    # 1.4 blocks lower is still inside the body: that was the head
    scoreboard players set #head {V} 0
    execute if entity @s[type=#wl:has_head] positioned ~ ~-1.4 ~ {box} if entity @s[dx=0,dy=0,dz=0] positioned ~.99 ~.99 ~.99 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set #head {V} 1
    execute if score #head {V} matches 1 run scoreboard players operation #d {V} *= #2 {V}
    execute if score #head {V} matches 1 run scoreboard players set #hitmark {V} 2
    execute if score #hitmark {V} matches 0 run scoreboard players set #hitmark {V} 1
    execute if score #kind {V} matches 3 if entity @s[tag=wl.hard] run function wl:gun/hard
    # it did not see that coming. The first bullet that hits pays, pellets of one shot count once
    execute if entity @s[type=#wl:diggers] run function wl:gun/ambush
    # skill XP: the health this takes off a monster
    execute if entity @s[type=#wl:hostile,tag=!wl.pet] store result score #h {V} run data get entity @s Health 100
    execute if entity @s[type=#wl:hostile,tag=!wl.pet] if score #h {V} > #d {V} run scoreboard players operation #h {V} = #d {V}
    execute if entity @s[type=#wl:hostile,tag=!wl.pet] run scoreboard players operation #gx {V} += #h {V}
    execute store result storage wl:gun d.n double 0.01 run scoreboard players get #d {V}
    data modify storage wl:gun d.type set from storage wl:gun s.type
    function wl:gun/hurt with storage wl:gun d
    execute if data storage wl:gun h{{ch:"lucky_charm"}} if entity @s[type=#wl:hostile,tag=!wl.pet] unless data entity @s {{DeathTime:0s,Health:0f}} run tag @s add wl.lives
    execute if data storage wl:gun h{{ch:"lucky_charm"}} if entity @s[type=#wl:hostile,tag=!wl.pet,tag=!wl.lives] run function wl:gun/charm
    tag @s remove wl.lives
    execute if score #kind {V} matches 1 run data modify entity @s Fire set value {SPECIAL['fire']['burn'] * 20}s
    execute if score #kind {V} matches 2 run function wl:mob/shock
    particle minecraft:damage_indicator ~ ~ ~ .1 .1 .1 .1 2
    """)
    c = PARTS["lucky_charm"]
    fn("gun/charm", f"""
    execute store result score #r {V} run random value 1..100
    execute if score #r {V} matches {c['luck'] + 1}.. run return 0
    execute store result storage wl:gun c.n int 1 run random value {c['scrap'][0]}..{c['scrap'][1]}
    function wl:gun/charm_drop with storage wl:gun c
    playsound minecraft:entity.experience_orb.pickup player @a ~ ~ ~ .4 1.4
    """)
    fn("gun/charm_drop", f"$summon minecraft:item ~ ~.5 ~ {{Item:{J(B['stack']('scrap')).replace('"count":1', '"count":$(n)').replace('"count": 1', '"count":$(n)')},PickupDelay:10}}")
    fn("gun/hard", f"scoreboard players set #w {V} {round(SPECIAL['ap']['hard'] * 2)}\nscoreboard players operation #d {V} *= #w {V}\nscoreboard players operation #d {V} /= #2 {V}")
    who = "@a[tag=wl.shooter,limit=1]"
    fn("gun/ambush", f"""
    function wl:mob/unaware
    execute if score #unaware {V} matches 0 run return 0
    {scale('#d', 'ambush', 1, who + ' wl.stealth')}
    execute if score #sly_paid {V} matches 1 run return 0
    scoreboard players set #sly_paid {V} 1
    execute as {who} run function wl:skill/ambushed
    """)
    fn("gun/hurt", "$damage @s $(n) wl:$(type) by @a[tag=wl.shooter,limit=1]")

    # ---- reload: F (swap hands) or firing an empty gun ----
    fn("gun/f_key", """
    # a gun in both hands: the one on the left goes into the backpack
    execute if items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{}}] run return run function wl:gun/two
    # F put the gun in the other hand: put both hands back as they were
    execute anchored eyes run summon minecraft:item_display ~ ~ ~ {Tags:["wl.hands"]}
    item replace entity @e[type=minecraft:item_display,tag=wl.hands,distance=..3,limit=1] contents from entity @s weapon.mainhand
    item replace entity @s weapon.mainhand from entity @s weapon.offhand
    item replace entity @s weapon.offhand from entity @e[type=minecraft:item_display,tag=wl.hands,distance=..3,limit=1] contents
    kill @e[type=minecraft:item_display,tag=wl.hands,distance=..3]
    function wl:gun/read
    # sneaking: the button works what is under the barrel
    execute if predicate wl:sneaking if data storage wl:gun h{rail:"launcher"} run return run function wl:gun/launch
    execute if predicate wl:sneaking if data storage wl:gun h{rail:"flashlight"} run return run function wl:gun/switch
    function wl:gun/reload_start
    """)
    fn("gun/two", """
    summon minecraft:item ~ ~.5 ~ {Tags:["wl.two"],PickupDelay:0,Item:{id:"minecraft:stone",count:1}}
    item replace entity @e[type=minecraft:item,tag=wl.two,distance=..2,limit=1] contents from entity @s weapon.offhand
    item replace entity @s weapon.offhand with minecraft:air
    tag @e[type=minecraft:item,tag=wl.two,distance=..2] remove wl.two
    """)
    # which rounds go in next: special ones out of the hotbar first, then normal ones. #swap = not what is in the gun now
    fn("gun/choose", f"""
    scoreboard players set #swap {V} 0
    execute if score #own {V} matches 1 run return run data modify storage wl:gun h.want set value "none"
    execute if score #own {V} matches 3..4 run return run data modify storage wl:gun h.want set value "none"
    data modify storage wl:gun h.want set value ""
    """ + "\n".join(f'execute if data storage wl:gun h{{want:""}} if items entity @s hotbar.* {pred(d["item"])} run data modify storage wl:gun h.want set value "{k}"' for k, d in SPECIAL.items()) + f"""
    execute if data storage wl:gun h{{want:""}} if data storage wl:gun h{{kind:"none"}} run data modify storage wl:gun h.want set value "none"
    execute if data storage wl:gun h{{want:""}} run function wl:gun/any_normal
    scoreboard players set #swap {V} 0
    execute store success score #swap {V} run data modify storage wl:gun h.want set from storage wl:gun h.kind
    execute if score #swap {V} matches 0 run return 0
    # that wrote over it, so find it again
    data modify storage wl:gun h.want set value "none"
    """ + "\n".join(f'execute if items entity @s hotbar.* {pred(d["item"])} run return run function wl:gun/want_{k}' for k, d in SPECIAL.items()) + """
    function wl:gun/normal with storage wl:gun h
    """)
    fn("gun/normal", "$data modify storage wl:gun s.ammo set from storage wl:guns all.$(id).none.ammo")
    for k, d in SPECIAL.items(): fn(f"gun/want_{k}", f'data modify storage wl:gun h.want set value "{k}"\ndata modify storage wl:gun s.ammo set value "{d["item"]}"')
    # the special ones ran out or went into the backpack: back to normal rounds, if there are any. The last ones in the gun are shot first
    fn("gun/any_normal", f"""
    function wl:gun/count_ammo
    execute if score #left_ammo {V} matches ..0 if score #ammo {V} matches 1.. run return run data modify storage wl:gun h.want set from storage wl:gun h.kind
    data modify storage wl:gun h.was set from storage wl:gun s.ammo
    function wl:gun/normal with storage wl:gun h
    function wl:gun/count_ammo
    data modify storage wl:gun s.ammo set from storage wl:gun h.was
    execute if score #left_ammo {V} matches 1.. run return run data modify storage wl:gun h.want set value "none"
    data modify storage wl:gun h.want set from storage wl:gun h.kind
    """)
    # what is still in the gun goes back into the backpack
    fn("gun/unload", f"""
    function wl:gun/unload_n with storage wl:gun h
    scoreboard players set #ammo {V} 0
    data modify storage wl:gun h.kind set from storage wl:gun h.want
    data modify storage wl:gun s.tag set value ""
    """ + "\n".join(f'execute if data storage wl:gun h{{kind:"{k}"}} run data modify storage wl:gun s.tag set value "  {d["short"]}"' for k, d in SPECIAL.items()))
    fn("gun/unload_n", f"""
    $data modify storage wl:gun o.ammo set from storage wl:guns all.$(id).none.ammo
    """ + "\n".join(f'execute if data storage wl:gun h{{kind:"{k}"}} run data modify storage wl:gun o.ammo set value "{d["item"]}"' for k, d in SPECIAL.items()) + f"""
    execute if score #ammo {V} matches ..0 run return 0
    execute store result storage wl:gun o.n int 1 run scoreboard players get #ammo {V}
    function wl:gun/give_back with storage wl:gun o
    """)
    fn("gun/give_back", "\n".join(f'$execute if data storage wl:gun o{{ammo:"{a}"}} run give @s {arg(a)} $(n)' for a in ammos))
    fn("gun/reload_start", f"""
    execute if score @s wl.rl matches 1.. run return 0
    function wl:gun/choose
    execute if score #swap {V} matches 0 if score #ammo {V} >= #mag {V} run return 0
    function wl:gun/count_ammo
    execute if score #left_ammo {V} matches ..0 run return run function wl:gun/hud
    function wl:skill/reload
    scoreboard players operation @s wl.rl = #reload {V}
    scoreboard players set @s wl.aimt 0
    scoreboard players set @s wl.auto 0
    scoreboard players set @s wl.q 0
    scoreboard players operation @s wl.rk = #shells {V}
    # down from the eyes for as long as it takes
    execute if score @s wl.eye matches 1 run scoreboard players set @s wl.back 1
    scoreboard players set @s wl.eye 0
    function wl:gun/save_slot
    playsound wl:reload_start player @a ~ ~ ~ .8
    function wl:gun/hud
    """)
    fn("gun/reload_tick", """
    scoreboard players remove @s wl.rl 1
    execute if score @s wl.rl matches 0 run function wl:gun/reload_done
    """)
    fn("gun/reload_done", f"""
    function wl:gun/read
    function wl:skill/reload
    function wl:gun/choose
    function wl:gun/count_ammo
    execute if score #left_ammo {V} matches 1.. if score #swap {V} matches 1 run function wl:gun/unload
    scoreboard players operation #n {V} = #mag {V}
    scoreboard players operation #n {V} -= #ammo {V}
    execute if score #shells {V} matches 1 if score #n {V} matches 2.. run scoreboard players set #n {V} 1
    execute if score #n {V} > #left_ammo {V} run scoreboard players operation #n {V} = #left_ammo {V}
    execute if score #n {V} matches ..0 run function wl:gun/reload_end
    execute if score #n {V} matches ..0 run return run function wl:gun/hud
    execute store result storage wl:gun t.n int 1 run scoreboard players get #n {V}
    function wl:gun/take_ammo with storage wl:gun t
    scoreboard players operation #ammo {V} += #n {V}
    scoreboard players operation #left_ammo {V} -= #n {V}
    function wl:gun/write
    # shotguns go on with the next shell
    execute if score #shells {V} matches 1 if score #ammo {V} < #mag {V} if score #left_ammo {V} matches 1.. run scoreboard players operation @s wl.rl = #reload {V}
    execute if score @s wl.rl matches 1.. run playsound wl:shell player @a ~ ~ ~ .8
    execute unless score @s wl.rl matches 1.. run playsound wl:reload_end player @a ~ ~ ~ .8
    execute unless score @s wl.rl matches 1.. run function wl:gun/reload_end
    function wl:gun/hud
    """)

    # ---- the ammo stands next to the hotbar: a line of no width at all, so it always starts in the middle, and letters that sit lower. See hud_fonts() ----
    def low(font, *parts): return ",".join(json.dumps({**p, "font": f"wl:{font}"}) for p in parts) + "," + ",".join(json.dumps({**p, "font": f"wl:{font}_back"}) for p in parts)
    num = lambda n, c: {"score": {"name": f"#{n}", "objective": V}, "color": c}; txt = lambda t, c: {"text": t, "color": c}
    def line(*parts): return "[" + ",".join(['""', json.dumps({"storage": "wl:gun", "nbt": "s.mode", "interpret": True}), json.dumps({"text": "\ue010", "font": "wl:hud"}), low("hud", *parts), low("hud_up", {"storage": "wl:gun", "nbt": "s.xp", "interpret": True}), json.dumps({"text": "\ue011", "font": "wl:hud"})]) + "]"
    kd = {"storage": "wl:gun", "nbt": "s.tag", "interpret": True, "color": "gold"}
    fn("gun/hud_refresh", "function wl:gun/read\nfunction wl:gun/hud")
    fn("gun/hud", f"""
    scoreboard players set @s wl.hud 20
    data modify storage wl:gun s.xp set value ""
    data modify storage wl:gun s.mode set value ""
    """ + "\n".join(f'    execute if data storage wl:gun h{{id:"{g}"}} run function wl:gun/hud_mode' for g in guns.SWITCH) + f"""
    execute if score @s wl.show matches 1.. run function wl:gun/hud_xp
    execute if score #ammo {V} matches ..0 run function wl:gun/choose
    function wl:gun/count_ammo
    execute if score @s wl.rl matches 1.. run return run title @s actionbar {line(txt("Reloading", "yellow"))}
    execute if score #ammo {V} matches ..0 run return run title @s actionbar {line(num("ammo", "red"), txt("/", "gray"), num("left_ammo", "gray"))}
    title @s actionbar {line(num("ammo", "white"), txt("/", "gray"), num("left_ammo", "gray"), kd)}
    """)
    # left of the hotbar: back to where the word starts, the word, and on to the middle. Something in the other hand has its slot there
    fn("gun/hud_mode", f"function wl:gun/mode_get\nscoreboard players set #far {V} 0\nexecute if items entity @s weapon.offhand * run scoreboard players set #far {V} 1\n" + "\n".join(f'execute if score #mode {V} matches {i} if score #far {V} matches {far} run data modify storage wl:gun s.mode set value {{text:"{MODE_AT[i, far]}{n}{MODE_BACK[far]}",font:"wl:hud",color:"white"}}' for i, n in enumerate(guns.MODES) for far in (0, 1)))
    fn("gun/hud_xp", "function wl:skill/tail\nexecute store result storage wl:skill t.got int 1 run scoreboard players get @s wl.got\nfunction wl:gun/hud_xp_show with storage wl:skill t")
    fn("gun/hud_xp_show", '$data modify storage wl:gun s.xp set value {text:"+$(got) XP",color:"$(col)"}')

    # ---- fitting scopes and accessories at the bench ----
    # what doesn't show is filled in: $(magn) = how much it holds, $(more) = names behind the others, $(line) = a line of its own when nothing else is fitted
    for g, s, m, u in looks():
        c = B["gun_comps"](g, s, "@@", m, u, (), "$(kind)"); lore = c["minecraft:lore"]; lore[1]["text"] = lore[1]["text"].split("Magazine")[0] + "Magazine $(magn)"; own = len(lore) == 3
        if own: lore[2]["text"] += "$(more)"
        c["minecraft:custom_data"]["gun"] |= {k: f"$({k})" for k in ("mg", "tr", "ch")}
        t = B["compstr"](c).replace('"@@"', "$(ammo)")
        if not own: a = J(lore)[:-1]; assert t.count(a) == 1; t = t.replace(a, a + "$(line)")
        fn(f"gun/make/{vid(g, s, m, u)}", f'$item replace entity @s weapon.mainhand with minecraft:{B["gun_base"](g, s)}' + t)
    fn("gun/make_it", f"""
    function wl:gun/numbers
    execute store result storage wl:gun h.magn int 1 run scoreboard players get #mag {V}
    data merge storage wl:gun {{h:{{more:"",line:"",vid:""}}}}
    """ + "\n".join(f'execute if data storage wl:gun h{{{field[k]}:"{k}"}} run function wl:gun/make_name {{n:"{PARTS[k]["name"]}"}}' for k in UNSEEN) + """
    execute unless data storage wl:gun h{more:""} run function wl:gun/make_line with storage wl:gun h
    function wl:gun/make_vid with storage wl:gun h
    """ + "\n".join(f'execute unless data storage wl:gun h{{{f}:"none"}} run function wl:gun/make_vid_{f} with storage wl:gun h' for f in ("scope", "mz", "rail")) + """
    function wl:gun/make_go with storage wl:gun h
    """)
    fn("gun/make_name", '$data modify storage wl:gun h.new set value ", $(n)"\nfunction wl:gun/make_join with storage wl:gun h')
    fn("gun/make_join", '$data modify storage wl:gun h.more set value "$(more)$(new)"')
    fn("gun/make_line", 'data modify storage wl:gun h.first set string storage wl:gun h.more 2\nfunction wl:gun/make_line_of with storage wl:gun h')
    fn("gun/make_line_of", "$data modify storage wl:gun h.line set value ',{\"text\":\"Fitted: $(first)\",\"color\":\"gray\",\"italic\":false}'")
    fn("gun/make_vid", '$data modify storage wl:gun h.vid set value "$(id)"')
    for f in ("scope", "mz", "rail"): fn(f"gun/make_vid_{f}", f'$data modify storage wl:gun h.vid set value "$(vid)_$({f})"')
    fn("gun/make_go", "$function wl:gun/make/$(vid) with storage wl:gun h")
    rails(B, V)
    rare = ["ammo_rocket", "ammo_flame", "ammo_slug"]
    fn("kit_found", "# testing: the guns nobody can build\n" + "\n".join(f"give @s {arg(g)}" for g in guns.FOUND) + "\n" + "\n".join(f"give @s {arg(a)} 64" for a in [*rare, "ammo_rifle"]))
    fn("kit_guns", "# testing: every gun, scopes and plenty of ammo\n" + "\n".join(f"give @s {arg(g)}" for g in guns.BENCH) + "\n" + "\n".join(f"give @s {arg(a)} 128" for a in ammos if a not in rare) + "\n" + "\n".join(f"give @s {arg(s)} 3" for s in [*SCOPES, *PARTS]) + f"\ngive @s {arg('grenade')} 16")

    # ---- tags and damage ----
    w(DP, "data/wl/tags/block/bullet_pass.json", {"values": ["#minecraft:replaceable", "#minecraft:flowers", "#minecraft:saplings", "#minecraft:crops", "#minecraft:climbable", "#minecraft:all_signs", "#minecraft:rails", "#minecraft:buttons", "#minecraft:pressure_plates", "#minecraft:wool_carpets",
        "#minecraft:fences", "#minecraft:fence_gates", "#minecraft:banners", "minecraft:iron_bars", "minecraft:torch", "minecraft:wall_torch", "minecraft:redstone_torch", "minecraft:redstone_wall_torch", "minecraft:soul_torch", "minecraft:soul_wall_torch", "minecraft:redstone_wire", "minecraft:tripwire", "minecraft:tripwire_hook", "minecraft:cobweb", "minecraft:lever", "minecraft:sugar_cane", "minecraft:brown_mushroom", "minecraft:red_mushroom", "minecraft:barrier", "minecraft:waxed_lightning_rod"]})
    w(DP, "data/wl/tags/entity_type/bullet_ignore.json", {"values": ["minecraft:" + x for x in "bat item experience_orb marker interaction item_display block_display text_display arrow spectral_arrow area_effect_cloud lightning_bolt fishing_bobber item_frame glow_item_frame painting leash_knot falling_block snowball egg mannequin".split()]})
    w(DP, "data/wl/tags/entity_type/has_head.json", {"values": ["minecraft:" + x for x in "zombie husk drowned zombie_villager skeleton stray bogged wither_skeleton villager wandering_trader pillager vindicator evoker illusioner witch piglin piglin_brute zombified_piglin".split()]})
    for t in ("bullet", "pellet"): w(DP, f"data/wl/damage_type/{t}.json", {"message_id": f"wl.{t}", "scaling": "never", "exhaustion": 0.1})
    w(DP, "data/minecraft/tags/damage_type/bypasses_cooldown.json", {"values": ["wl:bullet", "wl:pellet"]}); w(DP, "data/minecraft/tags/damage_type/no_knockback.json", {"values": ["wl:bullet"]})

    # ---- resource pack: models, scope view, sounds ----
    guns.palette().save(_mk(RP, "assets/wl/textures/item/gun_palette.png"))
    for g, s, m_, u_ in looks():
        els = []
        for x0, y0, z0, x1, y1, z1, c in guns.cubes(guns.shape(g, s, m_, u_)):
            u, v = guns.swatch(c); u, v = u / 2, v / 2; f = lambda a, b: {"texture": "#0", "uv": [u, v, u + min(4, max(.5, a / 4)), v + 4]}
            hw = (x1 - x0) / 2; els.append({"from": [round(8 + x0, 3), round(y0, 3), round(z0, 3)], "to": [round(8 + x1, 3), round(y1, 3), round(z1, 3)], "faces": {"north": f(hw * 2, 0), "south": f(hw * 2, 0), "east": f(z1 - z0, 0), "west": f(z1 - z0, 0), "up": f(hw * 2, 0), "down": f(hw * 2, 0)}})
        z0, z1 = guns.ends(g); n = z1 - z0; k = round(min(1, 15 / n * 1.12), 3); mid = (z0 + z1) / 2; small = n < 20
        # the game refuses a model with anything beyond -16 or 32. A long gun is drawn smaller and shown larger by as much
        far = max(abs(q - 8) for e in els for t in ("from", "to") for q in e[t]); show = DISPLAY(k, mid, small); by = 1
        if far > 24:
            by = 23.9 / far
            for e in els:
                for t in ("from", "to"): e[t] = [round(8 + (q - 8) * by, 3) for q in e[t]]
            show = {c: {**show.get(c, {}), "scale": [round(q / by, 4) for q in show.get(c, {}).get("scale", [1, 1, 1])]} for c in dict.fromkeys([*show, "gui", "ground", "fixed", "head", *(f"{a}person_{h}hand" for a in ("first", "third") for h in ("left", "right"))])}
            assert all(q <= 4 for c in show.values() for q in c["scale"]), (g, s, m_, u_)
        w(RP, f"assets/wl/models/item/{vid(g, s, m_, u_)}.json", {"textures": {"0": "wl:item/gun_palette", "particle": "wl:item/gun_palette"}, "gui_light": "front", "elements": els, "display": show})
        w(RP, f"assets/wl/items/{vid(g, s, m_, u_)}.json", {"hand_animation_on_swap": False, "model": look(vid(g, s, m_, u_), g, s, by)})
        # the same gun without what comes out while reloading: the pieces that stay are the first ones
        stay = len(guns.shape(g, s, m_, u_, clip=False)); w(RP, f"assets/wl/models/item/{vid(g, s, m_, u_)}_open.json", {"textures": {"0": "wl:item/gun_palette", "particle": "wl:item/gun_palette"}, "gui_light": "front", "elements": [e for e, b in zip(els, guns.shape(g, s, m_, u_)) if b not in guns.CLIPS[g]["own"]], "display": show}); assert stay == sum(b not in guns.CLIPS[g]["own"] for b in guns.shape(g, s, m_, u_))
        if s not in guns.GLASS:
            for end, how in (("_aim1", .35), ("_aim2", .75), ("_aim", 1), *([("_gone", None)] if s in guns.LENS else [])): w(RP, f"assets/wl/models/item/{vid(g, s, m_, u_)}{end}.json", {"parent": f"wl:item/{vid(g, s, m_, u_)}", "display": AIM(g, s, small, by, show, how)})
    for g in GUNS:
        els = []
        for x0, y0, z0, x1, y1, z1, c in guns.cubes(guns.clip(g)):
            u, v = guns.swatch(c); u, v = u / 2, v / 2; q = lambda a: {"texture": "#0", "uv": [u, v, u + min(4, max(.5, a / 4)), v + 4]}; k = CLIP_BY
            els.append({"from": [round(8 + n * k, 3) for n in (x0, y0 - 8, z0 - 8)], "to": [round(8 + n * k, 3) for n in (x1, y1 - 8, z1 - 8)], "faces": {**{d: q(z1 - z0) for d in ("east", "west")}, **{d: q(x1 - x0) for d in ("north", "south", "up", "down")}}})
        z0, z1 = guns.ends(g); show = DISPLAY(1, 8, z1 - z0 < 20); show = {c: {**d, "scale": [round(n / CLIP_BY, 4) for n in d["scale"]]} for c, d in show.items() if "person" in c}
        w(RP, f"assets/wl/models/item/clip_{g}.json", {"textures": {"0": "wl:item/gun_palette", "particle": "wl:item/gun_palette"}, "elements": els, "display": show})
    hud_fonts(B, RP)
    # a rocket on its way: nose to high z, the way it flies
    els = []
    for x0, y0, z0, x1, y1, z1, c in guns.cubes([(-6, 6.4, 5, 9.6, 1.6, "olive"), (5, 6.9, 7.4, 9.1, 1.1, "red"), (7.4, 7.5, 8.6, 8.5, .5, "red"), (-7, 7.6, -3, 8.4, 3, "black"), (-7, 5, -3, 11, .4, "black"), (-3, 6.2, -2, 9.8, 1.8, "steel")]):
        u, v = guns.swatch(c); face = {"texture": "#0", "uv": [u / 2, v / 2, u / 2 + 4, v / 2 + 4]}; els.append({"from": [8 + x0, y0, 8 + z0], "to": [8 + x1, y1, 8 + z1], "faces": {q: face for q in ("north", "south", "east", "west", "up", "down")}})
    w(RP, "assets/wl/models/item/missile.json", {"textures": {"0": "wl:item/gun_palette", "particle": "wl:item/gun_palette"}, "elements": els}); w(RP, "assets/wl/items/missile.json", {"model": {"type": "minecraft:model", "model": "wl:item/missile"}})
    def lens(k):
        im = Image.new("RGBA", (256, 256), (0, 0, 0, 255)); d = ImageDraw.Draw(im); d.ellipse((66, 66, 189, 189), fill=(0, 0, 0, 0)); d.ellipse((65, 65, 190, 190), outline=(36, 40, 48, 255), width=3); ink = (0, 0, 0, 235)
        if k == "scope":
            for a, b, wd in ((68, 108, 2), (147, 187, 2), (108, 147, 1)): d.line((a, 127, b, 127), fill=ink, width=wd); d.line((127, a, 127, b), fill=ink, width=wd)
            for i in range(1, 5): d.line((125 if i % 2 else 123, 127 + i * 7, 129 if i % 2 else 131, 127 + i * 7), fill=ink, width=1)
        elif k == "sniper4":
            for a, b, wd in ((68, 98, 3), (157, 187, 3), (98, 157, 1)): d.line((a, 127, b, 127), fill=ink, width=wd); d.line((127, a, 127, b), fill=ink, width=wd)
            for i in (-3, -2, -1, 1, 2, 3): d.rectangle((126 + i * 8, 126, 128 + i * 8, 128), fill=ink); d.rectangle((126, 126 + i * 8, 128, 128 + i * 8), fill=ink)
        else:
            d.arc((109, 109, 145, 145), 150, 390, fill=ink, width=1); d.line((127, 134, 127, 157), fill=ink, width=1)
            for i in range(1, 4): d.line((122 + i, 134 + i * 6, 132 - i, 134 + i * 6), fill=ink, width=1)
        d.point((127, 127), fill=(214, 30, 24, 255)); im.save(_mk(RP, f"assets/wl/textures/font/{k}.png"))
    for k in ("scope", "compact", "sniper4"): lens(k)
    import bedrock_guns; bedrock_guns.lens("sniper").save(_mk(RP, "assets/minecraft/textures/misc/spyglass_scope.png"))        # what the two strongest scopes show
    Image.new("RGBA", (256, 256), (0, 0, 0, 255)).save(_mk(RP, "assets/wl/textures/font/black.png"))
    H = 116; asc = H // 2 - 3                             # titles are drawn 4 times as large, centred: this covers the whole screen height
    w(RP, "assets/wl/font/scope.json", {"providers": [{"type": "bitmap", "file": "wl:font/black.png", "height": H, "ascent": asc, "chars": ["\ue000"]}, {"type": "space", "advances": {"\ue001": -1}}, {"type": "bitmap", "file": "wl:font/scope.png", "height": H, "ascent": asc, "chars": ["\ue002"]}, {"type": "bitmap", "file": "wl:font/compact.png", "height": H, "ascent": asc, "chars": ["\ue003"]}, {"type": "bitmap", "file": "wl:font/sniper4.png", "height": H, "ascent": asc, "chars": ["\ue004"]}]})
    guns.write_sounds(_mk(RP, "assets/wl/sounds/x")[:-2]); label = {**{g: d["name"] + " fires" for g, d in GUNS.items()}, "dry": "Gun clicks", "reload_start": "Gun reloads", "reload_end": "Gun reloaded", "shell": "Shell loads", "silenced": "Silenced gun fires", "launch": "Grenade launcher fires", "blocked": "Shield stops a bullet", "zap": "Electricity crackles", "spin": "Minigun spins up", "hit": "Bullet hits"}
    w(RP, "assets/wl/sounds.json", {k: {"subtitle": f"subtitles.wl.{k}", "sounds": [f"wl:{k}"]} for k in label})
    w(RP, "assets/wl/lang/en_us.json", {**{f"subtitles.wl.{k}": v for k, v in label.items()}, **{f"death.attack.wl.{t}": "%1$s was shot" for t in ("bullet", "pellet")}, **{f"death.attack.wl.{t}.player": "%1$s was shot by %2$s" for t in ("bullet", "pellet")}})

def rails(B, V):
    """What hangs under the barrel: flashlight, laser and grenade launcher."""
    fn, T, pred = B["fn"], B["T"], B["pred"]; F, L, G = PARTS["flashlight"], PARTS["laser"], PARTS["launcher"]
    # ---- flashlight: a light block where the beam ends and one on the way. A marker in each forgets it when the beam moves on
    fn("gun/switch", f"""
    scoreboard players add @s wl.nolamp 1
    execute if score @s wl.nolamp matches 2.. run scoreboard players set @s wl.nolamp 0
    playsound minecraft:block.lever.click player @a ~ ~ ~ .5 1.6
    execute if score @s wl.nolamp matches 1 run return run title @s actionbar {T("Light off", "gray")}
    title @s actionbar {T("Light on", "yellow")}
    """)
    fn("gun/torch", f"scoreboard players set #left {V} {F['reach']}\nexecute anchored eyes positioned ^ ^ ^ run function wl:gun/beam")
    r = F["reach"]
    fn("gun/beam", f"""
    execute unless block ~ ~ ~ #wl:bullet_pass positioned ^ ^ ^-1 run return run function wl:gun/glow
    """ + "\n".join(f"execute if score #left {V} matches {max(1, r - b + 1)}..{r - a} positioned ~ ~-.9 ~ as @e[type=minecraft:zombie,tag=wl.asleep,distance=..{round(.7 + F['wide'] * b, 1)}] at @s run function wl:mob/wake" for a, b in ((0, 4), (4, 9), (9, 14), (14, 20))) + f"""
    execute if score #left {V} matches {r - 5} run function wl:gun/glow
    execute if score #left {V} matches {r - 12} run function wl:gun/glow
    scoreboard players remove #left {V} 1
    execute if score #left {V} matches 0 run return run function wl:gun/glow
    execute positioned ^ ^ ^1 run function wl:gun/beam
    """)
    fn("gun/glow", f"""
    execute align xyz positioned ~.5 ~.5 ~.5 if entity @e[type=minecraft:marker,tag=wl.glow,distance=..0.4] run return run scoreboard players set @e[type=minecraft:marker,tag=wl.glow,distance=..0.4] wl.age 3
    execute unless block ~ ~ ~ #minecraft:air run return 0
    setblock ~ ~ ~ minecraft:light[level=13]
    execute align xyz positioned ~.5 ~.5 ~.5 run summon minecraft:marker ~ ~ ~ {{Tags:["wl.glow","wl.new"]}}
    execute align xyz positioned ~.5 ~.5 ~.5 run scoreboard players set @e[type=minecraft:marker,tag=wl.glow,distance=..0.4] wl.age 3
    """)
    fn("gun/glow_age", """
    scoreboard players remove @s wl.age 1
    execute if score @s wl.age matches 1.. run return 0
    execute if block ~ ~ ~ minecraft:light run setblock ~ ~ ~ minecraft:air
    kill @s
    """)
    # ---- laser: a red dot on whatever it points at
    fn("gun/laser", f"scoreboard players set #left {V} {L['reach'] * 2}\nexecute anchored eyes positioned ^ ^ ^1 run function wl:gun/dot")
    fn("gun/dot", f"""
    execute unless block ~ ~ ~ #wl:bullet_pass positioned ^ ^ ^-.4 run return run function wl:gun/dot_here
    execute positioned ~ ~-.9 ~ if entity @e[type=#wl:hostile,tag=!wl.pet,distance=..0.9] positioned ~ ~.9 ~ run return run function wl:gun/dot_here
    scoreboard players remove #left {V} 1
    execute if score #left {V} matches 1.. positioned ^ ^ ^.5 run function wl:gun/dot
    """)
    fn("gun/dot_here", "particle minecraft:dust{color:[1.0,0.05,0.05],scale:0.6} ~ ~ ~ 0 0 0 0 1 force")
    # ---- grenade launcher
    fn("gun/launch", f"""
    execute if score @s wl.gl matches 1.. run return run title @s actionbar {T("The next grenade is not in yet", "yellow")}
    execute store result score #n {V} run clear @s {pred("grenade")} 0
    execute if score #n {V} matches 0 run return run title @s actionbar {T("No grenades. Make some at a Chemistry Station", "yellow")}
    clear @s {pred("grenade")} 1
    scoreboard players set @s wl.gl {G['wait']}
    playsound wl:launch player @a ~ ~ ~ 2
    function wl:bomb/go_grenade
    rotate @s ~ ~-3
    scoreboard players remove #n {V} 1
    title @s actionbar [{T("Grenades left: ", "gray")},{{"score":{{"name":"#n","objective":"{V}"}},"color":"white"}}]
    scoreboard players set @s wl.hud 30
    """)
    fn("gun/next_grenade", "scoreboard players remove @s wl.gl 1\nexecute if score @s wl.gl matches 0 run playsound wl:reload_end player @s ~ ~ ~ .8 .8")

def _mk(root, path):
    import os; p = os.path.join(root, path); os.makedirs(os.path.dirname(p), exist_ok=True); return p
FRAMES = 10; CLIP_BY = .8                                # the number on the item while reloading is 10 + the step
def turn(k, by, small):
    """How far the gun turns its side to the eyes: around its middle, the muzzle up. k = how far, by = how much smaller it is drawn."""
    y, x, z = np.radians(np.array((45, 20, -25)) * k / 2); q = lambda a, i: np.array([np.cos(a), *(np.sin(a) * (n == i) for n in range(3))])
    def mul(a, b): return np.array([a[0] * b[0] - a[1:] @ b[1:], *(a[0] * b[1:] + b[0] * a[1:] + np.cross(a[1:], b[1:]))])
    Q = mul(mul(q(y, 1), q(x, 0)), q(z, 2)); rot = lambda v: mul(mul(Q, np.array([0, *v])), Q * [1, -1, -1, -1])[1:]
    P = 8 + (np.array((8, 9, 7)) - 8) * by; t = P + np.array((-7, 8, -10) if small else (-6, 4, -8)) * k * by - rot(P)
    return {"left_rotation": [round(float(n), 5) for n in (*Q[1:], Q[0])], "right_rotation": [0, 0, 0, 1], "scale": [1, 1, 1], "translation": [round(float(n) / 16, 5) for n in t]}
def look(v, g, s, by):
    """The number on the item says how far up at the eyes the gun is, step by step, or how far the reload is. The strongest scopes work like a spyglass instead."""
    m = lambda n: {"type": "minecraft:model", "model": f"wl:item/{v}{n}"}; hand = [f"{a}person_{h}hand" for a in ("first", "third") for h in ("right", "left")]
    ups = [] if s in guns.GLASS else ["_aim1", "_aim2", "_aim", *(["_gone"] if s in guns.LENS else [])]; y, z = guns.clip_way(g); small = guns.ends(g)[1] - guns.ends(g)[0] < 20
    def step(f):
        out = max(0, f - 4) / 4; c = {"type": "minecraft:model", "model": f"wl:item/clip_{g}"}
        if out: c["transformation"] = {"left_rotation": [0, 0, 0, 1], "right_rotation": [0, 0, 0, 1], "scale": [1, 1, 1], "translation": [0, round(y * out * CLIP_BY / 16, 4), round(z * out * CLIP_BY / 16, 4)]}
        k = [.3, .65, .9, 1][min(f, 4) - 1]
        # each is drawn at its own size, so each turns by itself
        o = [{"type": "minecraft:composite", "transformation": turn(k, by, small), "models": [m("_open")]}, *([{"type": "minecraft:composite", "transformation": turn(k, CLIP_BY, small), "models": [c]}] if out <= 1 else [])]
        return {"type": "minecraft:composite", "models": o}
    steps = [{"threshold": i, "model": m(n)} for i, n in enumerate(["", *ups])] + [{"threshold": FRAMES + f, "model": step(f)} for f in range(1, 10)]
    return {"type": "minecraft:select", "property": "minecraft:display_context", "cases": [{"when": hand, "model": {"type": "minecraft:range_dispatch", "property": "minecraft:custom_model_data", "index": 0, "entries": steps, "fallback": m("")}}], "fallback": m("")}
WIDE = {**{c: 6 for c in "ABCDEFGHJKLMNOPQRSTUVWXYZabcdeghjmnopqrsuvwxyz0123456789/+-%"}, "I": 4, "f": 5, "i": 2, "k": 5, "l": 3, "t": 4, " ": 4}      # how wide the game's own letters are, with the gap
MODE_AT = {(i, far): chr(0xe012 + 2 * i + far) for i in range(len(guns.MODES)) for far in (0, 1)}; MODE_BACK = "\ue020\ue021"; ASIDE = (98, 127)      # letters without a shape: how far left of the middle a mode ends
def hud_fonts(B, RP):
    """The game's own letters, lower down, and letters that only go back: together a text takes no room, and what comes next starts at the same place."""
    rows = ["\0" * 16] * 2 + ["".join(chr(i) for i in range(n, n + 16)) for n in range(32, 128, 16)] + ["\0" * 16] * 8; rows[7] = rows[7][:15] + "\0"; rows[2] = "\0" + rows[2][1:]
    for n, down in (("hud", 57), ("hud_up", 46)):
        B["w"](RP, f"assets/wl/font/{n}.json", {"providers": [{"type": "space", "advances": {" ": 4, "\ue010": 98, "\ue011": -98, **{c: -ASIDE[far] - sum(WIDE[q] for q in guns.MODES[i]) for (i, far), c in MODE_AT.items()}, **dict(zip(MODE_BACK, ASIDE))}}, {"type": "bitmap", "file": "minecraft:font/ascii.png", "ascent": 7 - down, "chars": rows}]})
        B["w"](RP, f"assets/wl/font/{n}_back.json", {"providers": [{"type": "space", "advances": {c: -k for c, k in WIDE.items()}}]})
def AIM(g, s, small, by, hip, how):
    """The line of sight runs through the middle of the screen. The game holds an item .56 to the right, .52 down and .72 away. how = how far up the gun is, None = out of sight."""
    k, far = .8, 9.5 if small else 7.4; at = [-8.96, round(8.32 - k * (guns.eye(g, s) - 8), 3), round(11.52 - 4 * k - far, 3)]; out = {}
    for h in ("right", "left"):
        d = f"firstperson_{h}hand"; mix = lambda a, b: round(a + (b - a) * how, 4); to = at if h == "right" else [-at[0], *at[1:]]
        out[d] = {"rotation": [0, 0, 0], "translation": [0, -80, 0] if how is None else [mix(a, b) for a, b in zip(hip[d]["translation"], to)], "scale": [round(k / by, 4) if how is None else mix(hip[d]["scale"][0], k / by)] * 3}
    return out
def GUI(k, mid):
    """Slides the tilted gun so its middle, not its grip, sits in the middle of the slot."""
    d = (mid - 8) * k; return [round(-d * .87, 2), round(d * .5, 2), 0]
def DISPLAY(k, mid, small):
    """How the gun sits in the hand, in menus and on the ground. k scales it to one slot, mid is the middle of its length."""
    c = lambda s: round((8 - mid) * s, 2)
    return {"gui": {"rotation": [-90, 120, 90], "translation": GUI(k * 1.13, mid), "scale": [round(k * 1.13, 3)] * 3}, "fixed": {"rotation": [0, 90, 0], "translation": [0, 0, 0], "scale": [k] * 3}, "ground": {"rotation": [0, 0, 0], "translation": [0, 2, 0], "scale": [.5] * 3},
            "head": {"rotation": [0, 90, 0], "translation": [0, 12, 0], "scale": [.8] * 3},
            **{f"thirdperson_{h}hand": {"rotation": [90, 0, 0], "translation": [0, 1.5, 2], "scale": [.72] * 3} for h in ("right", "left")}, **{f"firstperson_{h}hand": {"rotation": [0, 0, 0], "translation": [-1.2 if h == "right" else 1.2, 4.6 if small else 4.2, 0 if small else -1], "scale": [.62 if small else .6] * 3} for h in ("right", "left")}}
