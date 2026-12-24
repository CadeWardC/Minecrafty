"""Java skills: levels, XP, perks and what a death costs. Called by build_java.py, which passes its helpers.
Every skill is two scores, wl.<skill> and wl.<skill>_xp. Other files call the functions in wl:skill/."""
from skills import SKILLS, MAX, NEED, XP, AMMO, DEATH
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

def build(B):
    fn, T, J, arg = (B[k] for k in ("fn", "T", "J", "arg")); each = lambda f: "\n".join(f(i, k, d) for i, (k, d) in enumerate(SKILLS.items(), 1))
    KILLS = ("zombie", "husk", "zombie_villager", "drowned"); both = [x for k in SKILLS for x in (k, k + "_xp")]
    fn("skill/load", "\n".join(f"scoreboard objectives add wl.{o} dummy" for o in [*both, "show", "skill", "got", "lived"]) + f"""
    scoreboard objectives add wl.skills trigger
    scoreboard objectives add wl.died deathCount
    """ + "\n".join(f"scoreboard objectives add wl.k_{m} minecraft.killed:minecraft.{m}" for m in KILLS) + f"""
    scoreboard players set #1000 {V} 1000
    scoreboard players set #100 {V} 100
    scoreboard players set #24000 {V} 24000
    """)
    fn("skill/tick", f"""
    execute as @a unless score @s wl.mechanics matches 0.. run function wl:skill/reset
    scoreboard players enable @a wl.skills
    execute as @a[scores={{wl.skills=1..}}] run function wl:skill/open
    """ + "\n".join(f"execute as @a[scores={{wl.k_{m}=1..}}] at @s run function wl:skill/kill_{m}" for m in KILLS) + f"""
    execute as @a[scores={{wl.show=1..}}] run function wl:skill/fade
    scoreboard players add @a wl.lived 1
    # @e skips the dead, so this waits for the respawn
    execute as @e[type=minecraft:player,scores={{wl.died=1..}}] at @s run function wl:skill/died
    """)
    fn("skill/reset", "\n".join(f"scoreboard players set @s wl.{o} 0" for o in [*both, "show", "skill", "got", "lived", "died"]))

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

    # ---- /trigger wl.skills ----
    sc = lambda n: f'{{"score":{{"name":"{n}","objective":"{V}"}},"color":"white"}}'
    fn("skill/open", "scoreboard players set @s wl.skills 0\ndata modify storage wl:skill d set value {}\n" + each(lambda i, k, d: f"function wl:skill/page_{k}") + "\nfunction wl:skill/show with storage wl:skill d")
    body = [T(f"Skills grow as you use them, up to level {MAX}. Dying costs about half the levels in {" or ".join(map(str, DEATH["skills"]))} of them, at random.", "gray")]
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
    """ + each(lambda i, k, d: f"scoreboard players set #paid_{k} {V} 0") + f"\nexecute store result score #hits {V} run random value {DEATH['skills'][0]}..{DEATH['skills'][1]}\nfunction wl:skill/pay\n" + "\n".join(f"scoreboard players set @s wl.{o} 0" for o in ("show", "skill", "got", "died")) + f"""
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
