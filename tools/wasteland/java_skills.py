"""Java skills: levels, XP, perks and what a death costs. Called by build_java.py, which passes its helpers.
Every skill is two scores, wl.<skill> and wl.<skill>_xp. Other files call the functions in wl:skill/."""
from skills import SKILLS, MAX, NEED, XP, AMMO, DEATH, SNEAK, SHARE, GROUND, ORES, PICKS, ore_blocks
from data import MEDS
from undead import NIGHT

V = "wl.v"; PERK = {p: (k, d["perks"][p][0]) for k, d in SKILLS.items() for p in d["perks"]}
def scale(var, perk, sign, level=None):
    """Lines that make a number bigger or smaller by a perk. level = who holds the level, normally the player running this."""
    k, rate = PERK[perk]; op = f"scoreboard players operation {var} {V}"
    return f"""scoreboard players set #m {V} {sign * rate}
    scoreboard players operation #m {V} *= {level or f'@s wl.{k}'}
    scoreboard players add #m {V} 1000
    {op} *= #m {V}
    {op} /= #1000 {V}"""
def lucky(perk):
    """Lines that set #lucky to 1 as often as the perk says."""
    k, rate = PERK[perk]
    return f"""scoreboard players set #m {V} {rate}
    scoreboard players operation #m {V} *= @s wl.{k}
    execute store result score #r {V} run random value 1..1000
    scoreboard players set #lucky {V} 0
    execute if score #r {V} <= #m {V} run scoreboard players set #lucky {V} 1"""
TAIL = '{"storage":"wl:skill","nbt":"tail","interpret":true}'

MINED = [*GROUND, *(b for k in ORES for b in ore_blocks(k))]
def build(B):
    fn, T, J, arg, w, DP = (B[k] for k in ("fn", "T", "J", "arg", "w", "DP")); ALIVE = "gamemode=!creative,gamemode=!spectator,tag=!wl.safe"; each = lambda f: "\n".join(f(i, k, d) for i, (k, d) in enumerate(SKILLS.items(), 1))
    KILLS = ("zombie", "husk", "zombie_villager", "drowned"); both = [x for k in SKILLS for x in (k, k + "_xp")]
    fn("skill/load", "\n".join(f"scoreboard objectives add wl.{o} dummy" for o in [*both, "show", "skill", "got", "lived", "on_melee", "on_digging", "sx", "sz", "quiet"]) + f"""
    scoreboard objectives add wl.skills trigger
    scoreboard objectives add wl.died deathCount
    scoreboard objectives add wl.dealt minecraft.custom:minecraft.damage_dealt
    """ + "\n".join(f"scoreboard objectives add wl.k_{m} minecraft.killed:minecraft.{m}" for m in KILLS) + "\n" + "\n".join(f"scoreboard objectives add wl.d_{b} minecraft.mined:minecraft.{b}" for b in MINED) + f"""
    scoreboard players set #1000 {V} 1000
    scoreboard players set #100 {V} 100
    scoreboard players set #24000 {V} 24000
    """)
    fn("skill/tick", f"""
    execute as @a unless score @s wl.digging matches 0.. run function wl:skill/fresh
    scoreboard players enable @a wl.skills
    execute as @a[scores={{wl.dealt=1..}}] at @s run function wl:skill/hit
    execute if score #tick {V} matches 7 run function wl:skill/second
    # ore is paid at once, for the tool that dug it
    """ + "\n".join(f"execute as @a[scores={{wl.d_{b}=1..}}] run function wl:skill/dug_ore {{b:{b},k:{next(k for k in ORES if b in ore_blocks(k))}}}" for b in MINED if b not in GROUND) + f"""
    execute as @a[scores={{wl.skills=1..}}] run function wl:skill/open
    """ + "\n".join(f"execute as @a[scores={{wl.k_{m}=1..}}] at @s run function wl:skill/kill_{m}" for m in KILLS) + f"""
    execute as @a[scores={{wl.show=1..}}] run function wl:skill/fade
    scoreboard players add @a wl.lived 1
    # @e skips the dead, so this waits for the respawn
    execute as @e[type=minecraft:player,scores={{wl.died=1..}}] at @s run function wl:skill/died
    """)
    # somebody new, or from before some of the skills were there
    fn("skill/fresh", "\n".join(f"execute unless score @s wl.{o} = @s wl.{o} run scoreboard players set @s wl.{o} 0" for o in [*both, "show", "skill", "got", "lived", "died"]))

    # ---- XP: the caller puts the amount in #xp ----
    for i, (k, d) in enumerate(SKILLS.items(), 1):
        fn(f"skill/gain_{k}", f"""
        execute if score @s wl.{k} matches {MAX}.. run return 0
        execute if score #xp {V} matches ..0 run return 0
        execute unless score @s wl.skill matches {i} run scoreboard players set @s wl.got 0
        scoreboard players set @s wl.skill {i}
        scoreboard players operation @s wl.got += #xp {V}
        scoreboard players set @s wl.show 50
        scoreboard players operation @s wl.{k}_xp += #xp {V}
        function wl:skill/check_{k}
        """)
        fn(f"skill/need_{k}", f"scoreboard players set #need {V} {NEED[1]}\nscoreboard players operation #need {V} *= @s wl.{k}\nscoreboard players add #need {V} {NEED[0]}")
        fn(f"skill/check_{k}", f"""
        function wl:skill/need_{k}
        execute if score @s wl.{k}_xp < #need {V} run return 0
        scoreboard players operation @s wl.{k}_xp -= #need {V}
        scoreboard players add @s wl.{k} 1
        execute if score @s wl.{k} matches {MAX}.. run scoreboard players set @s wl.{k}_xp 0
        tellraw @s [{T(d['name'], d['color'])},{T(" is now level ", "gray")},{{"score":{{"name":"@s","objective":"wl.{k}"}},"color":"white"}},{T("  ")},{J({"text": "[Skills]", "color": "yellow", "click_event": {"action": "run_command", "command": "trigger wl.skills"}, "hover_event": {"action": "show_text", "value": "See what your skills do"}})}]
        execute at @s run playsound minecraft:entity.player.levelup player @s ~ ~ ~ .5 1.6
        execute if score @s wl.{k} matches ..{MAX - 1} run function wl:skill/check_{k}
        """)
        fn(f"skill/info_{k}", f"""
        function wl:skill/need_{k}
        scoreboard players operation #pct {V} = @s wl.{k}_xp
        scoreboard players operation #pct {V} *= #100 {V}
        scoreboard players operation #pct {V} /= #need {V}
        data modify storage wl:skill t merge value {{name:"{d['name']}",col:"{d['color']}"}}
        execute store result storage wl:skill t.lv int 1 run scoreboard players get @s wl.{k}
        execute store result storage wl:skill t.pct int 1 run scoreboard players get #pct {V}
        execute store result storage wl:skill t.got int 1 run scoreboard players get @s wl.got
        function wl:skill/info with storage wl:skill t
        """)
    fn("skill/info", '$data modify storage wl:skill tail set value {text:"$(pad)$(name) $(lv)  $(pct)%  +$(got) XP",color:"$(col)"}')
    # the end of the ammo line and the dashboard: empty unless a skill just went up
    fn("skill/tail", 'data modify storage wl:skill t.pad set value "    "\nfunction wl:skill/line')
    fn("skill/line", 'data modify storage wl:skill tail set value ""\nexecute unless score @s wl.show matches 1.. run return 0\n' + each(lambda i, k, d: f"execute if score @s wl.skill matches {i} run function wl:skill/info_{k}"))
    # anywhere else it gets a line of its own, a moment later so it doesn't wipe out another message
    fn("skill/fade", f"""
    scoreboard players remove @s wl.show 1
    execute if score @s wl.show matches 0 run return run scoreboard players set @s wl.got 0
    execute unless score @s wl.show matches 30 run return 0
    execute if score @s wl.on matches 1 run return 0
    data modify storage wl:skill t.pad set value ""
    function wl:skill/line
    title @s actionbar {TAIL}
    """)

    # ---- where XP comes from. (Bench: build_java.py, cars: java_cars.py, repairs: java_undead.py) ----
    for m in KILLS: fn(f"skill/kill_{m}", f"scoreboard players remove @s wl.k_{m} 1\nfunction wl:skill/kill\nexecute if score @s wl.k_{m} matches 1.. run function wl:skill/kill_{m}")
    fn("skill/kill", f"""
    scoreboard players set #xp {V} {XP['kill']}
    execute if score #night {V} matches 1 run scoreboard players set #xp {V} {XP['kill'] * NIGHT['xp']}
    function wl:skill/gain_scavenging
    {lucky('scrap')}
    execute if score #lucky {V} matches 1 run give @s {arg('scrap')} 1
    {lucky('ammo')}
    execute if score #lucky {V} matches 1 run give @s {arg(AMMO[0])} {(AMMO[1] + AMMO[2]) // 2}
    """)
    fn("skill/aim", "\n".join((scale("#dmg", "damage", 1), scale("#hip", "steady", -1), scale("#rec", "steady", -1))))
    fn("skill/reload", scale("#reload", "reload", -1))
    fn("skill/shot", f"scoreboard players operation #xp {V} = #gx {V}\nscoreboard players operation #xp {V} /= #100 {V}\nexecute if score #xp {V} matches 0 run scoreboard players set #xp {V} 1\nfunction wl:skill/gain_gunplay")
    fn("skill/repair", f"scoreboard players set #xp {V} {XP['repair']}\nfunction wl:skill/gain_building\n{lucky('keep_kit')}\nexecute if score #lucky {V} matches 1 run give @s {arg('repair_kit')}")
    fn("skill/drive", f"scoreboard players set #xp {V} {XP['drive']}\nfunction wl:skill/gain_driving")
    fn("skill/ram", f"scoreboard players operation #xp {V} = #cost {V}\nscoreboard players operation #xp {V} *= #3 {V}\nfunction wl:skill/gain_driving")

    # ---- once a second ----
    fn("skill/second", f"""
    execute as @a unless score @s wl.on_melee = @s wl.melee run function wl:skill/set_melee
    execute as @a unless score @s wl.on_digging = @s wl.digging run function wl:skill/set_digging
    scoreboard players add #two {V} 1
    execute if score #two {V} matches 2.. as @a[{ALIVE}] at @s run function wl:skill/sneak
    execute if score #two {V} matches 2.. run scoreboard players set #two {V} 0
    """ + "\n".join(f"execute as @a[scores={{wl.d_{b}=1..}}] run function wl:skill/dug_ground {{b:{b}}}" for b in MINED if b in GROUND))

    # ---- attributes that follow a level. A death takes them away with the levels ----
    def follow(k, mods): fn(f"skill/set_{k}", f"scoreboard players operation @s wl.on_{k} = @s wl.{k}\n" + "\n".join(f"attribute @s minecraft:{a} modifier remove wl:{p}" for p, a, _, _ in mods) + f"\nexecute if score @s wl.{k} matches ..0 run return 0\n" + "\n".join(f"scoreboard players set #m {V} {PERK[p][1]}\nscoreboard players operation #m {V} *= @s wl.{k}\nexecute store result storage wl:skill a.{p} double {f} run scoreboard players get #m {V}" for p, _, f, _ in mods) + f"\nfunction wl:skill/put_{k} with storage wl:skill a"); fn(f"skill/put_{k}", "\n".join(f"$attribute @s minecraft:{a} modifier add wl:{p} $({p}) {how}" for p, a, _, how in mods))
    follow("melee", [("strength", "attack_damage", .001, "add_multiplied_total"), ("shove", "attack_knockback", .0008, "add_value")])
    follow("digging", [("dig", "block_break_speed", .001, "add_multiplied_total")])

    # ---- melee: wl.dealt is what the game says a hit took off, in tenths. Guns, cars and traps don't count there ----
    fn("skill/hit", f"""
    tag @s add wl.me
    scoreboard players set #hit {V} 0
    scoreboard players operation #dealt {V} = @s wl.dealt
    scoreboard players set @s wl.dealt 0
    execute as @e[type=#wl:hostile,tag=!wl.pet,distance=..8] run function wl:skill/was_hit
    """ + "\n".join(f"execute if score @s wl.k_{m} matches 1.. run scoreboard players set #hit {V} 1" for m in KILLS) + f"""
    execute if score #hit {V} matches 1 as @e[type=#wl:diggers,distance=..8,tag=wl.struck] at @s run function wl:skill/stab
    tag @e[distance=..8,tag=wl.struck] remove wl.struck
    execute if score #hit {V} matches 1 run function wl:skill/swung
    tag @s remove wl.me
    """)
    # by this player, in the last half second. Not only this tick: a zombie that is looking for somebody gets nudged, and a hit right after that does not start the clock again
    fn("skill/was_hit", f"""
    execute store result score #ago {V} run data get entity @s HurtTime
    execute if score #ago {V} matches ..0 run return 0
    scoreboard players set #mine {V} 0
    execute on attacker if entity @s[tag=wl.me] run scoreboard players set #mine {V} 1
    execute if score #mine {V} matches 0 run return 0
    scoreboard players set #hit {V} 1
    tag @s add wl.struck
    """)
    fn("skill/swung", f"scoreboard players operation #xp {V} = #dealt {V}\nscoreboard players add #xp {V} 5\nscoreboard players set #w {V} 10\nscoreboard players operation #xp {V} /= #w {V}\nexecute if score #xp {V} matches ..0 run scoreboard players set #xp {V} 1\nfunction wl:skill/gain_melee")
    # a zombie that was not after anybody: the rest of the damage comes on top
    fn("skill/stab", f"""
    function wl:mob/unaware
    execute if score #unaware {V} matches 0 run return 0
    scoreboard players set #m {V} {PERK['ambush'][1]}
    scoreboard players operation #m {V} *= @a[tag=wl.me,limit=1] wl.stealth
    scoreboard players operation #m {V} *= #dealt {V}
    execute store result storage wl:skill a.n double .0001 run scoreboard players get #m {V}
    execute if score #m {V} matches 1.. run function wl:skill/stab_more with storage wl:skill a
    execute as @a[tag=wl.me,limit=1] run function wl:skill/ambushed
    """)
    fn("skill/stab_more", "$damage @s $(n) wl:stab by @a[tag=wl.me,limit=1]")
    fn("skill/ambushed", f"scoreboard players set #xp {V} {XP['ambush']}\nfunction wl:skill/gain_stealth")
    w(DP, "data/wl/damage_type/stab.json", {"message_id": "wl.stab", "scaling": "never", "exhaustion": 0.1})

    # ---- stealth: getting somewhere, sneaking, close to zombies that have not noticed. Every 2 seconds ----
    fn("skill/sneak", f"""
    execute store result score #x {V} run data get entity @s Pos[0] 100
    execute store result score #z {V} run data get entity @s Pos[2] 100
    scoreboard players operation @s wl.sx -= #x {V}
    scoreboard players operation @s wl.sz -= #z {V}
    scoreboard players set #far {V} 0
    execute unless score @s wl.sx matches -{round(SNEAK['move'] * 100)}..{round(SNEAK['move'] * 100)} run scoreboard players set #far {V} 1
    execute unless score @s wl.sz matches -{round(SNEAK['move'] * 100)}..{round(SNEAK['move'] * 100)} run scoreboard players set #far {V} 1
    scoreboard players operation @s wl.sx = #x {V}
    scoreboard players operation @s wl.sz = #z {V}
    execute if score #far {V} matches 0 run return 0
    execute unless predicate wl:sneaking run return 0
    execute unless entity @e[type=#wl:diggers,distance=..{SNEAK['near']}] run return 0
    scoreboard players set #all {V} 1
    execute as @e[type=#wl:diggers,distance=..{SNEAK['near']}] run function wl:skill/calm
    execute if score #all {V} matches 0 run return 0
    scoreboard players set #xp {V} {XP['sneak']}
    function wl:skill/gain_stealth
    """)
    fn("skill/calm", f"function wl:mob/unaware\nexecute if score #unaware {V} matches 0 run scoreboard players set #all {V} 0")

    # ---- medic. The advancement comes before the medicine works, so the missing health is still missing ----
    for k, d in MEDS.items():
        if not any(e == "regeneration" for e, _, _ in d["effects"]): continue          # painkillers and the like heal nothing
        regen = next(t for e, a, t in d["effects"] if e == "regeneration"); points = sum(t * 2 ** a // 50 if e == "regeneration" else 4 * 2 ** a for e, a, t in d["effects"])
        w(DP, f"data/wl/advancement/{k}.json", {"criteria": {"use": {"trigger": "minecraft:consume_item", "conditions": {"item": {"predicates": {"minecraft:custom_data": {"wl": k}}}}}}, "rewards": {"function": f"wl:skill/{k}"}})
        fn(f"skill/{k}", f"""
        advancement revoke @s only wl:{k}
        scoreboard players set #points {V} {points * 10}
        scoreboard players set #time {V} {regen}
        function wl:skill/heal
        {lucky('spare')}
        execute if score #lucky {V} matches 1 run give @s {arg(k)}
        """)
    fn("skill/heal", f"""
    scoreboard players operation #h {V} = #points {V}
    {scale('#h', 'heal', 1)}
    # longer: a point of health takes 25 ticks
    scoreboard players operation #more {V} = #h {V}
    scoreboard players operation #more {V} -= #points {V}
    scoreboard players set #w {V} 25
    scoreboard players operation #more {V} *= #w {V}
    scoreboard players set #w {V} 10
    scoreboard players operation #more {V} /= #w {V}
    scoreboard players operation #time {V} += #more {V}
    execute store result storage wl:skill a.s int .05 run scoreboard players get #time {V}
    execute if score #more {V} matches 1.. at @s run function wl:skill/regen with storage wl:skill a
    function wl:skill/missing
    scoreboard players operation #h {V} < #miss {V}
    scoreboard players operation #done {V} = #h {V}
    scoreboard players set #share {V} {PERK['share'][1]}
    scoreboard players operation #share {V} *= @s wl.medic
    scoreboard players operation #share {V} *= #points {V}
    scoreboard players operation #share {V} /= #1000 {V}
    tag @s add wl.me
    execute if score #share {V} matches 1.. at @s as @a[tag=!wl.me,distance=..{SHARE},gamemode=!creative,gamemode=!spectator] run function wl:skill/friend
    tag @s remove wl.me
    scoreboard players operation #xp {V} = #done {V}
    scoreboard players set #w {V} {XP['heal']}
    scoreboard players operation #xp {V} *= #w {V}
    scoreboard players set #w {V} 10
    scoreboard players operation #xp {V} /= #w {V}
    execute if score #xp {V} matches 1.. run function wl:skill/gain_medic
    """)
    fn("skill/regen", "$effect give @s minecraft:regeneration $(s) 1 true")
    fn("skill/missing", f"execute store result score #miss {V} run attribute @s minecraft:max_health get 10\nexecute store result score #now {V} run data get entity @s Health 10\nscoreboard players operation #miss {V} -= #now {V}")
    fn("skill/friend", f"""
    function wl:skill/missing
    execute if score #miss {V} matches ..0 run return 0
    execute if entity @s[nbt={{Health:0f}}] run return 0
    scoreboard players operation #miss {V} < #share {V}
    scoreboard players operation #done {V} += #miss {V}
    execute store result storage wl:skill a.s int .125 run scoreboard players add #share {V} 7
    scoreboard players remove #share {V} 7
    function wl:skill/regen with storage wl:skill a
    tellraw @s [{{"selector":"@a[tag=wl.me,limit=1]","color":"dark_green"}},{T(" patched you up.", "gray")}]
    """)

    # ---- digging: the game counts the blocks, this pays for them ----
    fn("skill/dug_ground", f"""
    $scoreboard players operation #dug {V} = @s wl.d_$(b)
    $scoreboard players set @s wl.d_$(b) 0
    scoreboard players operation #xp {V} = #dug {V}
    {f"scoreboard players set #w {V} {XP['dig']}" if XP['dig'] != 1 else ""}
    {f"scoreboard players operation #xp {V} *= #w {V}" if XP['dig'] != 1 else ""}
    function wl:skill/gain_digging
    function wl:skill/find
    """)
    fn("skill/find", f"execute if score #dug {V} matches ..0 run return 0\nscoreboard players remove #dug {V} 1\n{lucky('find')}\nexecute if score #lucky {V} matches 1 run give @s {arg('scrap')} 1\nfunction wl:skill/find")
    fn("skill/dug_ore", f"$scoreboard players operation #dug {V} = @s wl.d_$(b)\n$scoreboard players set @s wl.d_$(b) 0\n$function wl:skill/ore_$(k)")
    for i in range(len(PICKS)): w(DP, f"data/wl/tags/item/pick_{i}.json", {"values": [f"minecraft:{m}_pickaxe" for p in PICKS[i:] for m in p]})
    for k, (item, n, tier) in ORES.items(): fn(f"skill/ore_{k}", f"""
    execute if score #dug {V} matches ..0 run return 0
    execute unless items entity @s weapon.mainhand #wl:pick_{tier} run return 0
    # silk touch gives the block back: nothing for that, or one ore would pay for ever
    execute if items entity @s weapon.mainhand *[minecraft:enchantments~[{{enchantments:"minecraft:silk_touch"}}]] run return 0
    scoreboard players remove #dug {V} 1
    scoreboard players set #xp {V} {XP['ore']}
    function wl:skill/gain_digging
    {lucky('find')}
    execute if score #lucky {V} matches 1 run give @s {arg('scrap')} 1
    {lucky('ore')}
    execute if score #lucky {V} matches 1 run give @s {arg(item) if item in B["ITEMS"] else "minecraft:" + item} {n}
    function wl:skill/ore_{k}
    """)

    # ---- /trigger wl.skills ----
    sc = lambda n: f'{{"score":{{"name":"{n}","objective":"{V}"}},"color":"white"}}'
    fn("skill/open", "scoreboard players set @s wl.skills 0\ndata modify storage wl:skill d set value {}\n" + each(lambda i, k, d: f"function wl:skill/page_{k}") + "\nfunction wl:skill/show with storage wl:skill d")
    body = [T(f"Skills grow as you use them, up to level {MAX}. Dying costs about half the levels in {" to ".join(map(str, DEATH["skills"]))} of them, at random.", "gray")]
    for k, d in SKILLS.items():
        fn(f"skill/page_{k}", f"function wl:skill/need_{k}\nexecute store result storage wl:skill d.{k} int 1 run scoreboard players get @s wl.{k}\nexecute store result storage wl:skill d.{k}_xp int 1 run scoreboard players get @s wl.{k}_xp\nexecute store result storage wl:skill d.{k}_need int 1 run scoreboard players get #need {V}\n" +
           "\n".join(f"scoreboard players set #m {V} {r}\nscoreboard players operation #m {V} *= @s wl.{k}\nexecute store result storage wl:skill d.{p} int .1 run scoreboard players get #m {V}" for p, (r, _) in d["perks"].items()) + f"\nfunction wl:skill/note_{k} with storage wl:skill d\nexecute if score @s wl.{k} matches {MAX}.. run data modify storage wl:skill d.{k}_note set value \"highest level\"")
        fn(f"skill/note_{k}", f'$data modify storage wl:skill d.{k}_note set value "$({k}_xp) of $({k}_need) XP"')
        body.append("[" + ",".join([T(d["name"], d["color"], bold=True), f'{{text:"  level $({k})",color:"white"}}', f'{{text:"   $({k}_note)",color:"dark_gray"}}', T("\n" + d["how"], "gray")] + [f'{{text:"\\n{t.replace("{}", f"$({p})")}",color:"white"}}' for p, (_, t) in d["perks"].items()]) + "]")
    fn("skill/show", "$" + f'dialog show @s {{type:"minecraft:notice",title:{T("Skills", "gold", bold=True)},body:[' + ",".join(f'{{type:"minecraft:plain_message",contents:{b},width:320}}' for b in body) + f'],pause:false,after_action:"close",action:{{label:{T("Close")}}}}}')

    # ---- death: gear drops as always, and it costs about half of a few skills at random ----
    for k, d in SKILLS.items(): fn(f"skill/pay_{k}", f"""
    scoreboard players set #paid_{k} {V} 1
    execute store result score #death {V} run random value {DEATH['percent'][0]}..{DEATH['percent'][1]}
    scoreboard players operation #old {V} = @s wl.{k}
    scoreboard players operation #m {V} = @s wl.{k}
    scoreboard players operation #m {V} *= #death {V}
    scoreboard players add #m {V} 99
    scoreboard players operation #m {V} /= #100 {V}
    scoreboard players operation #sum {V} += #m {V}
    scoreboard players operation @s wl.{k} -= #m {V}
    scoreboard players set @s wl.{k}_xp 0
    tellraw @s [{T(d['name'], d['color'])},{T(" drops from ", "gray")},{sc('#old')},{T(" to ", "gray")},{{"score":{{"name":"@s","objective":"wl.{k}"}},"color":"white"}}]
    """)
    # picks one of the skills that have levels and were not hit yet, then goes on
    fn("skill/pay", f"""
    execute if score #hits {V} matches ..0 run return 0
    scoreboard players remove #hits {V} 1
    scoreboard players set #can {V} 0
    """ + each(lambda i, k, d: f"execute if score #paid_{k} {V} matches 0 if score @s wl.{k} matches 1.. run scoreboard players add #can {V} 1") + f"""
    execute if score #can {V} matches 0 run return 0
    execute store result score #pick {V} run random value 0..999999
    scoreboard players operation #pick {V} %= #can {V}
    scoreboard players add #pick {V} 1
    """ + each(lambda i, k, d: f"execute if score #paid_{k} {V} matches 0 if score @s wl.{k} matches 1.. run scoreboard players remove #pick {V} 1\nexecute if score #paid_{k} {V} matches 0 if score @s wl.{k} matches 1.. if score #pick {V} matches 0 run return run function wl:skill/hit_{k}"))
    for k in SKILLS: fn(f"skill/hit_{k}", f"function wl:skill/pay_{k}\nfunction wl:skill/pay")
    fn("skill/died", f"""
    scoreboard players set #sum {V} 0
    """ + each(lambda i, k, d: f"scoreboard players set #paid_{k} {V} 0") + f"\nexecute store result score #hits {V} run random value {DEATH['skills'][0]}..{DEATH['skills'][1]}\nfunction wl:skill/pay\n" + "\n".join(f"scoreboard players set @s wl.{o} 0" for o in ("show", "skill", "got", "died", "on_melee", "on_digging")) + f"""
    scoreboard players operation #days {V} = @s wl.lived
    scoreboard players operation #days {V} /= #24000 {V}
    scoreboard players set @s wl.lived 0
    title @s times 10 70 20
    execute if score #sum {V} matches 0 run title @s subtitle {T("You had no skill levels to lose", "gray")}
    execute if score #sum {V} matches 1 run title @s subtitle {T("It cost you 1 skill level", "gray")}
    execute if score #sum {V} matches 2.. run title @s subtitle [{T("It cost you ", "gray")},{sc('#sum')},{T(" skill levels", "gray")}]
    title @s title {T("You died", "red")}
    tellraw @s [{T("Days survived: ", "gray")},{sc('#days')},{T(". Your gear is where you died.", "gray")}]
    """)
    fn("kit_skills", "# testing: every skill at the highest level\n" + each(lambda i, k, d: f"scoreboard players set @s wl.{k} {MAX}\nscoreboard players set @s wl.{k}_xp 0"))
