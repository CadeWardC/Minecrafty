"""Java guns: held right-click fires, sneak aims, F reloads. Called by build_java.py, which passes its helpers."""
import guns
from guns import GUNS, SCOPES, variants, vid, stats
from java_skills import TAIL, scale
from PIL import Image, ImageDraw

def build(B):
    w, fn, T, J, DP, RP, OV, pred, arg = (B[k] for k in ("w", "fn", "T", "J", "DP", "RP", "OV", "pred", "arg"))
    ammos = list(dict.fromkeys(d["ammo"] for d in GUNS.values()))
    V = "wl.v"; ISGUN = "*[minecraft:custom_data~{gun:{}}]"

    # ---- numbers go into storage as whole numbers (x100) and are looked up by gun and scope ----
    table = {}
    for g, s in variants():
        d = stats(g, s); m = 2 / d["zoom"] - 1
        table.setdefault(g, {})[s] = dict(name=d["name"], ammo=d["ammo"], sound=g, mag=d["mag"], dmg=int(d["damage"] * 100), delay=d["delay"], auto=int(d["auto"]), reload=d["reload"], shells=int(d["shells"]), pellets=d["pellets"], pierce=d["pierce"],
            hip=round(d["hip"] * 100), aim=round(d["aim"] * 100), rng=d["range"], rng_aim=d["range_aim"], rec=round(d["recoil"] * 100), rec_aim=round(d["recoil_aim"] * 100), sniper=int(s == "sniper"), overlay=int(s == "scope"),
            slow=0.0 if s == "sniper" else round(max(m, 0.02) - 1, 2), type="pellet" if d["pellets"] > 1 else "bullet")
    NUM = ["mag", "dmg", "delay", "auto", "reload", "shells", "pellets", "pierce", "hip", "aim", "rng", "rng_aim", "rec", "rec_aim", "sniper", "overlay"]
    OBJ = ["hold", "cd", "rl", "aim", "aimt", "slot", "on", "hud", "over"]
    fn("gun/load", "\n".join(f"scoreboard objectives add wl.{o} dummy" for o in OBJ) + f"\nscoreboard players set #2 {V} 2\nscoreboard players set #4 {V} 4\nscoreboard players set #100 {V} 100\ndata modify storage wl:guns all set value {J(table)}")

    # ---- every tick, every player ----
    fn("gun/tick", "\n".join(f"scoreboard players add @a wl.{o} 0" for o in ("hold", "aim", "on")) + f"""
    scoreboard players remove @a[scores={{wl.cd=1..}}] wl.cd 1
    scoreboard players remove @a[scores={{wl.hold=1..}}] wl.hold 1
    execute as @a at @s if items entity @s weapon.offhand {ISGUN} run function wl:gun/f_key
    execute as @a at @s if items entity @s weapon.mainhand {ISGUN} run function wl:gun/held
    execute as @a[scores={{wl.on=1}}] unless items entity @s weapon.mainhand {ISGUN} run function wl:gun/put_away
    """)
    fn("gun/held", f"""
    scoreboard players set @s wl.on 1
    execute if score @s wl.aim matches 1 run function wl:gun/check_slot
    execute if score @s wl.aim matches 0 if score @s wl.rl matches 1.. run function wl:gun/check_slot
    execute if score @s wl.aim matches 0 unless score @s wl.rl matches 1.. if score @s wl.aimt matches 1.. run function wl:gun/check_slot
    scoreboard players set #aiming {V} 0
    execute if predicate wl:sneaking run scoreboard players set #aiming {V} 1
    execute unless score @s wl.aim = #aiming {V} run function wl:gun/aim_change
    execute if score @s wl.rl matches 1.. run function wl:gun/reload_tick
    execute if score @s wl.aimt matches 1.. if score @s wl.hold matches 0 run function wl:gun/release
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
    execute if score @s wl.aim matches 1 run function wl:gun/aim_off
    """)
    fn("gun/put_away", """
    scoreboard players set @s wl.on 0
    function wl:gun/stop
    title @s actionbar ""
    """)

    # ---- aiming: slowing the player narrows the view, which is the only zoom a pack can control ----
    fn("gun/aim_change", f"""
    execute if score #aiming {V} matches 0 run return run function wl:gun/aim_off
    scoreboard players set @s wl.aim 1
    function wl:gun/save_slot
    function wl:gun/read
    function wl:gun/zoom with storage wl:gun s
    execute if score #overlay {V} matches 1 run function wl:gun/overlay
    """)
    fn("gun/zoom", "attribute @s minecraft:movement_speed modifier remove wl:aim\n$attribute @s minecraft:movement_speed modifier add wl:aim $(slow) add_multiplied_total")
    over = '{"text":"\\uE000\\uE001\\uE002\\uE001\\uE000","font":"wl:scope","shadow_color":0}'
    fn("gun/overlay", f"scoreboard players set @s wl.over 1\ntitle @s times 0 72000 0\ntitle @s title {over}")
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
    function wl:gun/lookup with storage wl:gun h
    """ + f"execute store result score #ammo {V} run data get storage wl:gun h.ammo\n" + "\n".join(f"execute store result score #{n} {V} run data get storage wl:gun s.{n}" for n in NUM))
    fn("gun/lookup", "$data modify storage wl:gun s set from storage wl:guns all.$(id).$(scope)")
    tag = '{gun:{ammo:$(ammo)}}'
    fn("gun/write", f"execute store result storage wl:gun h.ammo int 1 run scoreboard players get #ammo {V}\nfunction wl:gun/write_ammo with storage wl:gun h")
    for root, key in (("", "function"), (OV + "/", "type")): w(DP, f"{root}data/wl/function/gun/write_ammo.mcfunction", f'$item modify entity @s weapon.mainhand {{"{key}":"minecraft:set_custom_data","tag":{tag}}}\n')
    fn("gun/count_ammo", f"scoreboard players set #left_ammo {V} 0\n" + "\n".join(f'execute if data storage wl:gun s{{ammo:"{a}"}} store result score #left_ammo {V} run clear @s {pred(a)} 0' for a in ammos))
    fn("gun/take_ammo", "\n".join(f'$execute if data storage wl:gun s{{ammo:"{a}"}} run clear @s {pred(a)} $(n)' for a in ammos))

    # ---- trigger: this advancement fires every tick while right-click is held ----
    w(DP, "data/wl/advancement/use_gun.json", {"criteria": {"use": {"trigger": "minecraft:using_item", "conditions": {"item": {"predicates": {"minecraft:custom_data": {"gun": {}}}}}}}, "rewards": {"function": "wl:gun/use"}})
    fn("gun/use", f"""
    advancement revoke @s only wl:use_gun
    scoreboard players operation #was {V} = @s wl.hold
    scoreboard players set @s wl.hold 2
    execute unless items entity @s weapon.mainhand {ISGUN} run return 0
    execute if score #was {V} matches 1.. if score @s wl.cd matches 1.. unless score @s wl.aimt matches 1.. run return 0
    function wl:gun/read
    execute if score #sniper {V} matches 1 run return run function wl:gun/scoping
    execute if score #auto {V} matches 0 if score #was {V} matches 1.. run return 0
    execute at @s run function wl:gun/try_fire
    """)
    # sniper scope: hold to look through it, let go to fire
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
    execute if score @s wl.cd matches 1.. run return 0
    execute if score @s wl.rl matches 1.. if score #shells {V} matches 0 run return 0
    execute if score @s wl.rl matches 1.. if score #ammo {V} matches ..0 run return 0
    scoreboard players set @s wl.rl 0
    execute if score #ammo {V} matches ..0 run return run function wl:gun/dry
    function wl:gun/fire with storage wl:gun s
    """)
    fn("gun/dry", """
    scoreboard players set @s wl.cd 8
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
    execute if score #sniper {V} matches 0 if score @s wl.aim matches 1 run scoreboard players set #aimed {V} 1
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
    execute if score #hitmark {V} matches 2 run playsound wl:hit player @s ~ ~ ~ .7 1.5
    execute if score #gx {V} matches 1.. run function wl:skill/shot
    # recoil
    execute store result score #ry {V} run random value -40..40
    scoreboard players operation #ry {V} *= #rec {V}
    execute store result storage wl:gun r.y double 0.0001 run scoreboard players get #ry {V}
    execute store result storage wl:gun r.p double -0.01 run scoreboard players get #rec {V}
    function wl:gun/recoil with storage wl:gun r
    function wl:gun/hud
    """)
    fn("gun/recoil", "$rotate @s ~$(y) ~$(p)")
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
    execute if score #d {V} matches 0 run particle minecraft:crit ~ ~-.08 ~ 0 0 0 0 1
    execute if score #left {V} matches 1.. positioned ^ ^ ^.5 run function wl:gun/step
    """)
    fn("gun/hit_block", "particle minecraft:smoke ^ ^ ^-.4 .05 .05 .05 .01 3\nparticle minecraft:crit ^ ^ ^-.4 .05 .05 .05 .1 3\nplaysound minecraft:block.stone.hit block @a ~ ~ ~ .5 1.6")
    fn("gun/hit_mob", f"""
    # only living, not yet dead things
    execute if score #bodies {V} matches ..0 run return 0
    execute unless data entity @s {{DeathTime:0s}} run return 0
    tag @s add wl.hit
    scoreboard players remove #bodies {V} 1
    scoreboard players operation #d {V} = #dmg {V}
    execute if score #left {V} <= #far {V} run scoreboard players operation #d {V} /= #2 {V}
    # 1.4 blocks lower is still inside the body: that was the head
    scoreboard players set #head {V} 0
    execute if entity @s[type=#wl:has_head] positioned ~ ~-1.4 ~ {box} if entity @s[dx=0,dy=0,dz=0] positioned ~.99 ~.99 ~.99 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set #head {V} 1
    execute if score #head {V} matches 1 run scoreboard players operation #d {V} *= #2 {V}
    execute if score #head {V} matches 1 run scoreboard players set #hitmark {V} 2
    execute if score #hitmark {V} matches 0 run scoreboard players set #hitmark {V} 1
    # it did not see that coming. The first bullet that hits pays, pellets of one shot count once
    execute if entity @s[type=#wl:diggers] run function wl:gun/ambush
    # skill XP: the health this takes off a monster
    execute if entity @s[type=#wl:hostile] store result score #h {V} run data get entity @s Health 100
    execute if entity @s[type=#wl:hostile] if score #h {V} > #d {V} run scoreboard players operation #h {V} = #d {V}
    execute if entity @s[type=#wl:hostile] run scoreboard players operation #gx {V} += #h {V}
    execute store result storage wl:gun d.n double 0.01 run scoreboard players get #d {V}
    data modify storage wl:gun d.type set from storage wl:gun s.type
    function wl:gun/hurt with storage wl:gun d
    particle minecraft:damage_indicator ~ ~ ~ .1 .1 .1 .1 2
    """)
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
    # F put the gun in the other hand: put both hands back as they were
    execute anchored eyes run summon minecraft:item_display ~ ~ ~ {Tags:["wl.hands"]}
    item replace entity @e[type=minecraft:item_display,tag=wl.hands,distance=..3,limit=1] contents from entity @s weapon.mainhand
    item replace entity @s weapon.mainhand from entity @s weapon.offhand
    item replace entity @s weapon.offhand from entity @e[type=minecraft:item_display,tag=wl.hands,distance=..3,limit=1] contents
    kill @e[type=minecraft:item_display,tag=wl.hands,distance=..3]
    function wl:gun/read
    function wl:gun/reload_start
    """)
    fn("gun/reload_start", f"""
    execute if score @s wl.rl matches 1.. run return 0
    execute if score #ammo {V} >= #mag {V} run return 0
    function wl:gun/count_ammo
    execute if score #left_ammo {V} matches ..0 run return run function wl:gun/hud
    function wl:skill/reload
    scoreboard players operation @s wl.rl = #reload {V}
    scoreboard players set @s wl.aimt 0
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
    function wl:gun/count_ammo
    scoreboard players operation #n {V} = #mag {V}
    scoreboard players operation #n {V} -= #ammo {V}
    execute if score #shells {V} matches 1 if score #n {V} matches 2.. run scoreboard players set #n {V} 1
    execute if score #n {V} > #left_ammo {V} run scoreboard players operation #n {V} = #left_ammo {V}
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
    function wl:gun/hud
    """)

    # ---- ammo line above the hotbar ----
    sc = lambda n, c: f'{{"score":{{"name":"#{n}","objective":"{V}"}},"color":"{c}"}}'
    nm = '{"storage":"wl:gun","nbt":"s.name","interpret":true,"color":"gray"}'
    fn("gun/hud_refresh", "function wl:gun/read\nfunction wl:gun/hud")
    fn("gun/hud", f"""
    scoreboard players set @s wl.hud 20
    function wl:skill/tail
    function wl:gun/count_ammo
    execute if score @s wl.rl matches 1.. run return run title @s actionbar [{nm},{T("   ")},{sc("ammo", "gray")},{T(" / ", "dark_gray")},{sc("left_ammo", "gray")},{T("   Reloading", "yellow")},{TAIL}]
    execute if score #ammo {V} matches ..0 if score #left_ammo {V} matches ..0 run return run title @s actionbar [{nm},{T("   Out of ammo", "red")},{TAIL}]
    execute if score #ammo {V} matches ..0 run return run title @s actionbar [{nm},{T("   ")},{sc("ammo", "red")},{T(" / ", "dark_gray")},{sc("left_ammo", "gray")},{T("   Press F to reload", "yellow")},{TAIL}]
    title @s actionbar [{nm},{T("   ")},{sc("ammo", "white")},{T(" / ", "dark_gray")},{sc("left_ammo", "gray")},{TAIL}]
    """)

    # ---- fitting scopes at the bench ----
    for g, s in variants(): fn(f"gun/make/{g}_{s}", f'$item replace entity @s weapon.mainhand with minecraft:{B["gun_base"](g, s)}' + B["compstr"](B["gun_comps"](g, s, "@@")).replace('"@@"', "$(ammo)"))
    say = lambda text, col: f'data modify storage wl:ui d.msg set value {J(text)}\ndata modify storage wl:ui d.col set value "{col}"\n'
    bad = "playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1\nfunction wl:bench/fit"
    btns = [B["btn"](T(d["name"]), 51 + i, T(d["tip"], "gray")) for i, d in enumerate(SCOPES.values())] + [B["btn"](T("Take it off"), 54, T("Get the scope back", "gray"))]
    fn("bench/fit", f"""
    data modify storage wl:ui d.gun set value "nothing"
    data modify storage wl:ui d.fit set value ""
    execute if items entity @s weapon.mainhand {ISGUN} run function wl:bench/fit_name
    function wl:bench/fit_show with storage wl:ui d
    """)
    fn("bench/fit_name", "function wl:gun/read\ndata modify storage wl:ui d.gun set from storage wl:gun s.name\n" + "\n".join(f'execute if data storage wl:gun h{{scope:"{s}"}} run data modify storage wl:ui d.fit set value "  with {d["name"]}"' for s, d in SCOPES.items()))
    fn("bench/fit_show", "$" + B["dialog"](T("Fit a Scope", "yellow", bold=True), ["[" + T("In your hand:  ", "gray") + ',{text:"$(gun)$(fit)",color:"yellow"}]', '{text:"$(msg)",color:"$(col)"}'], btns, 2, f'{{label:{T("Back")},action:{{type:"minecraft:run_command",command:"trigger wl.use set 1"}}}}'))
    old = "\n".join(f'execute if data storage wl:ui o{{scope:"{x}"}} run give @s {arg(x)}' for x in SCOPES)
    for s in [*SCOPES, "none"]:
        nice = SCOPES[s]["name"] if s != "none" else ""
        fn(f"bench/fit_{s}", f"execute unless items entity @s weapon.mainhand {ISGUN} run return run function wl:bench/fit_hold\nfunction wl:gun/read\n" + (f"""
        execute if data storage wl:gun h{{scope:"none"}} run return run function wl:bench/fit_bare
        """ if s == "none" else f"""
        execute if data storage wl:gun h{{scope:"{s}"}} run return run function wl:bench/fit
        execute store result score #n {V} run clear @s {pred(s)} 0
        execute if score #n {V} matches 0 run return run function wl:bench/fit_{s}_missing
        execute store success score #n {V} run function wl:bench/fit_{s}_ok with storage wl:gun h
        execute if score #n {V} matches 0 run return run function wl:bench/fit_{s}_wrong
        clear @s {pred(s)} 1
        """) + f"""
        data modify storage wl:ui o set from storage wl:gun h
        function wl:bench/fit_{s}_make with storage wl:gun h
        function wl:gun/stop
        {old}
        {say("Fitted " + nice if nice else "Scope taken off", "green")}playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1.3
        function wl:bench/fit
        """)
        fn(f"bench/fit_{s}_make", f"$function wl:gun/make/$(id)_{s} {{ammo:$(ammo)}}")
        if nice:
            fn(f"bench/fit_{s}_ok", f"$return run execute if data storage wl:guns all.$(id).{s}")
            fn(f"bench/fit_{s}_missing", say(f"You need a {nice}. Build one in the Scopes tab", "red") + bad)
            fn(f"bench/fit_{s}_wrong", say(f"The {nice} does not fit this gun", "red") + bad)
    fn("bench/fit_hold", say("Hold the gun in your main hand first", "red") + bad); fn("bench/fit_bare", say("This gun has no scope", "red") + bad)
    fn("kit_guns", "# testing: every gun, scopes and plenty of ammo\n" + "\n".join(f"give @s {arg(g)}" for g in GUNS) + "\n" + "\n".join(f"give @s {arg(a)} 128" for a in ammos) + "\n" + "\n".join(f"give @s {arg(s)} 3" for s in SCOPES))

    # ---- tags and damage ----
    w(DP, "data/wl/tags/block/bullet_pass.json", {"values": ["#minecraft:replaceable", "#minecraft:flowers", "#minecraft:saplings", "#minecraft:crops", "#minecraft:climbable", "#minecraft:all_signs", "#minecraft:rails", "#minecraft:buttons", "#minecraft:pressure_plates", "#minecraft:wool_carpets",
        "#minecraft:fences", "#minecraft:fence_gates", "#minecraft:banners", "minecraft:iron_bars", "minecraft:torch", "minecraft:wall_torch", "minecraft:redstone_torch", "minecraft:redstone_wall_torch", "minecraft:soul_torch", "minecraft:soul_wall_torch", "minecraft:redstone_wire", "minecraft:tripwire", "minecraft:tripwire_hook", "minecraft:cobweb", "minecraft:lever", "minecraft:sugar_cane", "minecraft:brown_mushroom", "minecraft:red_mushroom", "minecraft:barrier", "minecraft:waxed_lightning_rod"]})
    w(DP, "data/wl/tags/entity_type/bullet_ignore.json", {"values": ["minecraft:" + x for x in "item experience_orb marker interaction item_display block_display text_display arrow spectral_arrow area_effect_cloud lightning_bolt fishing_bobber item_frame glow_item_frame painting leash_knot falling_block snowball egg mannequin".split()]})
    w(DP, "data/wl/tags/entity_type/has_head.json", {"values": ["minecraft:" + x for x in "zombie husk drowned zombie_villager skeleton stray bogged wither_skeleton villager wandering_trader pillager vindicator evoker illusioner witch piglin piglin_brute zombified_piglin".split()]})
    for t in ("bullet", "pellet"): w(DP, f"data/wl/damage_type/{t}.json", {"message_id": f"wl.{t}", "scaling": "never", "exhaustion": 0.1})
    w(DP, "data/minecraft/tags/damage_type/bypasses_cooldown.json", {"values": ["wl:bullet", "wl:pellet"]}); w(DP, "data/minecraft/tags/damage_type/no_knockback.json", {"values": ["wl:bullet"]})

    # ---- resource pack: models, scope view, sounds ----
    guns.palette().save(_mk(RP, "assets/wl/textures/item/gun_palette.png"))
    for g, s in variants():
        els = []
        for z0, y0, z1, y1, hw, c in guns.shape(g, s):
            u, v = guns.swatch(c); u, v = u / 2, v / 2; f = lambda a, b: {"texture": "#0", "uv": [u, v, u + min(4, max(.5, a / 4)), v + 4]}
            els.append({"from": [round(8 - hw, 3), round(y0, 3), round(z0, 3)], "to": [round(8 + hw, 3), round(y1, 3), round(z1, 3)], "faces": {"north": f(hw * 2, 0), "south": f(hw * 2, 0), "east": f(z1 - z0, 0), "west": f(z1 - z0, 0), "up": f(hw * 2, 0), "down": f(hw * 2, 0)}})
        z0, z1 = guns.ends(g); n = z1 - z0; k = round(min(1, 15 / n * 1.12), 3); mid = (z0 + z1) / 2; small = n < 20
        w(RP, f"assets/wl/models/item/{vid(g, s)}.json", {"textures": {"0": "wl:item/gun_palette", "particle": "wl:item/gun_palette"}, "gui_light": "front", "elements": els, "display": DISPLAY(k, mid, small)})
        w(RP, f"assets/wl/items/{vid(g, s)}.json", {"hand_animation_on_swap": False, "model": {"type": "minecraft:model", "model": f"wl:item/{vid(g, s)}"}})
    lens = Image.new("RGBA", (256, 256), (0, 0, 0, 255)); d = ImageDraw.Draw(lens); d.ellipse((66, 66, 189, 189), fill=(0, 0, 0, 0)); d.ellipse((65, 65, 190, 190), outline=(36, 40, 48, 255), width=3)
    for a, b, wd in ((68, 108, 2), (147, 187, 2), (108, 147, 1)): d.line((a, 127, b, 127), fill=(0, 0, 0, 235), width=wd); d.line((127, a, 127, b), fill=(0, 0, 0, 235), width=wd)
    for i in range(1, 5): d.line((125 if i % 2 else 123, 127 + i * 7, 129 if i % 2 else 131, 127 + i * 7), fill=(0, 0, 0, 220), width=1)
    d.point((127, 127), fill=(214, 30, 24, 255)); lens.save(_mk(RP, "assets/wl/textures/font/scope.png")); Image.new("RGBA", (256, 256), (0, 0, 0, 255)).save(_mk(RP, "assets/wl/textures/font/black.png"))
    H = 116; asc = H // 2 - 3                             # titles are drawn 4 times as large, centred: this covers the whole screen height
    w(RP, "assets/wl/font/scope.json", {"providers": [{"type": "bitmap", "file": "wl:font/black.png", "height": H, "ascent": asc, "chars": ["\ue000"]}, {"type": "space", "advances": {"\ue001": -1}}, {"type": "bitmap", "file": "wl:font/scope.png", "height": H, "ascent": asc, "chars": ["\ue002"]}]})
    guns.write_sounds(_mk(RP, "assets/wl/sounds/x")[:-2]); label = {**{g: d["name"] + " fires" for g, d in GUNS.items()}, "dry": "Gun clicks", "reload_start": "Gun reloads", "reload_end": "Gun reloaded", "shell": "Shell loads", "hit": "Bullet hits"}
    w(RP, "assets/wl/sounds.json", {k: {"subtitle": f"subtitles.wl.{k}", "sounds": [f"wl:{k}"]} for k in label})
    w(RP, "assets/wl/lang/en_us.json", {**{f"subtitles.wl.{k}": v for k, v in label.items()}, **{f"death.attack.wl.{t}": "%1$s was shot" for t in ("bullet", "pellet")}, **{f"death.attack.wl.{t}.player": "%1$s was shot by %2$s" for t in ("bullet", "pellet")}})

def _mk(root, path):
    import os; p = os.path.join(root, path); os.makedirs(os.path.dirname(p), exist_ok=True); return p
def GUI(k, mid):
    """Slides the tilted gun so its middle, not its grip, sits in the middle of the slot."""
    d = (mid - 8) * k; return [round(-d * .87, 2), round(d * .5, 2), 0]
def DISPLAY(k, mid, small):
    """How the gun sits in the hand, in menus and on the ground. k scales it to one slot, mid is the middle of its length."""
    c = lambda s: round((8 - mid) * s, 2)
    return {"gui": {"rotation": [-90, 120, 90], "translation": GUI(k * 1.13, mid), "scale": [round(k * 1.13, 3)] * 3}, "fixed": {"rotation": [0, 90, 0], "translation": [0, 0, 0], "scale": [k] * 3}, "ground": {"rotation": [0, 0, 0], "translation": [0, 2, 0], "scale": [.5] * 3},
            "head": {"rotation": [0, 90, 0], "translation": [0, 12, 0], "scale": [.8] * 3},
            **{f"thirdperson_{h}hand": {"rotation": [90, 0, 0], "translation": [0, 1.5, 2], "scale": [.72] * 3} for h in ("right", "left")}, **{f"firstperson_{h}hand": {"rotation": [0, 0, 0], "translation": [-1.2 if h == "right" else 1.2, 4.6 if small else 4.2, 0 if small else -1], "scale": [.62 if small else .6] * 3} for h in ("right", "left")}}
