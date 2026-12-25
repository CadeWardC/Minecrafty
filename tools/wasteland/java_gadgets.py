"""Java side of gadgets.py. Whoever steers something is a spectator that looks out of an item_display ("eye"), while a mannequin stands where the body is.
All of it carries the number of the player (wl.pid). Called by build_java.py, which passes its helpers."""
import gadgets as G, power as P
from gear import FLY
from gadgets import CAR, DRONE, CAM, ZIP, GADGETS
V = "wl.v"

def build(B):
    w, fn, T, J, DP, OV, pred, arg, stack = (B[k] for k in ("w", "fn", "T", "J", "DP", "OV", "pred", "arg", "stack")); lines = lambda f, l: "\n".join(f(x) for x in l)
    EYE = "@e[type=minecraft:item_display,tag=wl.my,limit=1]"; BODY = "@e[type=minecraft:mannequin,tag=wl.my"; HULL = "@e[type=minecraft:pig,tag=wl.my,limit=1]"; WHO = "@a[tag=wl.who,limit=1]"; PASS = "#wl:bullet_pass"
    bar = lambda text, col, who="@s": f"title {who} actionbar {T(text, col)}"; sound = lambda s, vol, pitch: f"playsound minecraft:{s} player @a ~ ~ ~ {vol} {pitch}"
    num = lambda n, c="white": f'{{score:{{name:"{n}",objective:"{V}"}},color:"{c}"}}'; key = lambda t: T(t, "yellow"); say = lambda t: T(t, "gray")
    p = {"entity": "this", "predicate": {"minecraft:type_specific/player": {"input": {"sneak": True}}}}
    w(DP, "data/wl/predicate/key_sneak.json", {"condition": "minecraft:entity_properties", **p}); w(DP, f"{OV}/data/wl/predicate/key_sneak.json", {"type": "minecraft:entity_properties", **p})
    # wl.gad what is steered (1 car, 2 drone, 3 cameras, 4 watching the explosion), wl.gt ticks since it began, wl.bat seconds left, wl.gs speed, wl.gh how long a turn key is held, wl.cam which camera, wl.gm the game mode from before
    fn("gad/load", lines(lambda o: f"scoreboard objectives add wl.{o} dummy", ("gad", "gt", "bat", "gs", "gh", "cam", "gm", "gn", "gw", "zf")) + "\nscoreboard objectives add wl.left minecraft.custom:minecraft.leave_game")
    fn("gad/tick", f"""
    execute as @a[scores={{wl.left=1..}}] run function wl:gad/rejoin
    execute as @a[tag=wl.remote] at @s run function wl:gad/player
    execute as @e[type=minecraft:item_display,tag=wl.zseat] at @s run function wl:zip/fly
    scoreboard players add #gd {V} 1
    execute if score #gd {V} matches 100.. as @e[tag=wl.gadget] run function wl:gad/stray
    execute if score #gd {V} matches 100.. run scoreboard players set #gd {V} 0
    """)
    fn("gad/rejoin", "scoreboard players set @s wl.left 0\nexecute if entity @s[tag=wl.remote] run function wl:gad/end")
    # nobody steers this any more
    fn("gad/stray", f"scoreboard players set #ok {V} 0\nscoreboard players operation #p {V} = @s wl.pid\nexecute as @a[tag=wl.remote] if score @s wl.pid = #p {V} run scoreboard players set #ok {V} 1\nexecute if score #ok {V} matches 0 run function wl:gad/away")

    # ------------------------------------------------------------ using the item. Like the bombs: this fires every tick while right-click is held
    for i, k in enumerate(GADGETS):
        w(DP, f"data/wl/advancement/use_{k}.json", {"criteria": {"use": {"trigger": "minecraft:using_item", "conditions": {"item": {"predicates": {"minecraft:custom_data": {"gadget": k}}}}}}, "rewards": {"function": f"wl:gad/use_{k}"}})
        most = GADGETS[k][2]
        fn(f"gad/use_{k}", f"""
        advancement revoke @s only wl:use_{k}
        execute if score @s wl.th matches 1.. run return 0
        scoreboard players set @s wl.th 20
        execute if entity @s[tag=wl.remote] run return 0
        execute unless items entity @s weapon.mainhand {pred(k)} run return run {bar("Hold it in your main hand", "yellow")}
        scoreboard players set #d {V} 0
        execute store result score #d {V} run data get entity @s SelectedItem.components."minecraft:damage"
        scoreboard players set #b {V} {most}
        scoreboard players operation #b {V} -= #d {V}
        execute if score #b {V} matches ..1 run return run {bar("The battery is empty. Carry it to a running Charging Station", "red")}
        scoreboard players set #in {V} 0
        execute on vehicle run scoreboard players set #in {V} 1
        execute if score #in {V} matches 1 run return run {bar("Get out first", "yellow")}
        scoreboard players operation @s wl.bat = #b {V}
        scoreboard players set @s wl.gad {i + 1}
        execute at @s run function wl:gad/begin
        """)
        # battery back into the item
        # newer versions call the kind of modifier "type"
        d = {"damage": round((G.CHARGE["step"][k] - .5) / most, 5), "add": True}; w(DP, f"data/wl/item_modifier/charge_{k}.json", {"function": "minecraft:set_damage", **d}); w(DP, f"{OV}/data/wl/item_modifier/charge_{k}.json", {"type": "minecraft:set_damage", **d})
        fn(f"gad/battery_{k}", f"execute if score @s wl.bat matches ..0 run scoreboard players set @s wl.bat 1\nscoreboard players set #b {V} {most}\nscoreboard players operation #b {V} -= @s wl.bat\nexecute store result storage wl:gad b.n int 1 run scoreboard players get #b {V}\nfunction wl:gad/battery with storage wl:gad b")
    fn("gad/battery", '$item modify entity @s weapon.mainhand {function:"minecraft:set_components",type:"minecraft:set_components",components:{"minecraft:damage":$(n)}}')
    shape = lambda k, up: f',item:{{id:"minecraft:music_disc_5",count:1,components:{{"minecraft:item_model":"wl:{k}_model"}}}},item_display:"none",transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,{up}f,0f],scale:[.8f,.8f,.8f]}}'
    NEW = "@e[tag=wl.gadget,tag=wl.new,distance=..6]"
    fn("gad/begin", f"""
    # where the body is, to come back to
    execute store result storage wl:gad t.pid int 1 run scoreboard players get @s wl.pid
    {lines(lambda q: f"data modify storage wl:gad t.{q[0]} set from entity @s {q[1]}", (("x", "Pos[0]"), ("y", "Pos[1]"), ("z", "Pos[2]"), ("yaw", "Rotation[0]"), ("pitch", "Rotation[1]"), ("dim", "Dimension")))}
    function wl:gad/keep with storage wl:gad t
    execute store result score @s wl.gm run data get entity @s playerGameType
    scoreboard players set @s wl.gt 0
    scoreboard players set @s wl.gs 0
    scoreboard players set @s wl.gh 0
    scoreboard players set @s wl.gw 0
    summon minecraft:mannequin ~ ~ ~ {{Tags:["wl.gadget","wl.new","wl.stand"],Invulnerable:1b,immovable:1b,PersistenceRequired:1b,hide_description:1b}}
    tp @e[type=minecraft:mannequin,tag=wl.new,distance=..2] ~ ~ ~ ~ ~
    data modify entity @e[type=minecraft:mannequin,tag=wl.new,distance=..2,limit=1] profile.id set from entity @s UUID
    execute if score @s wl.gad matches 1 rotated ~ 0 positioned ~ ~.1 ~ run function wl:gad/car_out
    execute if score @s wl.gad matches 2 rotated ~ 0 positioned ~ ~1.6 ~ run function wl:gad/drone_out
    execute if score @s wl.gad matches 3 rotated ~ 0 positioned ~ ~1.6 ~ run summon minecraft:item_display ~ ~ ~ {{Tags:["wl.gadget","wl.new","wl.eye"],teleport_duration:1}}
    scoreboard players operation {NEW} wl.pid = @s wl.pid
    tag {NEW} remove wl.new
    tag @s add wl.remote
    gamemode spectator
    """)
    fn("gad/keep", "$data modify storage wl:gad p.n$(pid) set from storage wl:gad t")
    fn("gad/car_out", f"""
    execute if block ^ ^ ^1 {PASS} run return run execute positioned ^ ^ ^1 run function wl:gad/car_make
    function wl:gad/car_make
    """)
    fn("gad/car_make", f"""
    summon minecraft:pig ~ ~ ~ {{Tags:["wl.gadget","wl.new"],Silent:1b,Invulnerable:1b,PersistenceRequired:1b,DeathLootTable:"minecraft:empty",active_effects:[{{id:"minecraft:invisibility",amplifier:0,duration:-1,show_particles:0b}}],attributes:[{{id:"minecraft:scale",base:.45}},{{id:"minecraft:movement_speed",base:0}},{{id:"minecraft:step_height",base:1.1}},{{id:"minecraft:jump_strength",base:0}},{{id:"minecraft:knockback_resistance",base:1}}]}}
    team join wl.car @e[type=minecraft:pig,tag=wl.new,distance=..1]
    summon minecraft:item_display ~ ~{CAR['eye']} ~ {{Tags:["wl.gadget","wl.new","wl.eye"],teleport_duration:2{shape('rc_car', round(.4 - CAR['eye'], 2))}}}
    tp @e[type=minecraft:item_display,tag=wl.new,distance=..1] ~ ~{CAR['eye']} ~ ~ {CAR['look']}
    {sound("block.lever.click", ".8", "1.6")}
    """)
    fn("gad/drone_out", f"""
    execute if block ^ ^ ^1 {PASS} run return run execute positioned ^ ^ ^1 run function wl:gad/drone_make
    function wl:gad/drone_make
    """)
    fn("gad/drone_make", f"""
    summon minecraft:item_display ~ ~ ~ {{Tags:["wl.gadget","wl.new","wl.eye"],teleport_duration:2{shape('drone', 0)}}}
    tp @e[type=minecraft:item_display,tag=wl.new,distance=..1] ~ ~ ~ ~ {DRONE['look']}
    {sound("block.beacon.activate", ".5", "2")}
    """)

    # ------------------------------------------------------------ every tick for whoever steers something
    fn("gad/player", f"""
    scoreboard players operation #pid {V} = @s wl.pid
    scoreboard players add @s wl.gt 1
    tag @e[tag=wl.my] remove wl.my
    execute as @e[tag=wl.gadget] if score @s wl.pid = #pid {V} run tag @s add wl.my
    execute unless entity {EYE} run return run function wl:gad/end
    # the client has to know the eye before it can look through it. Now and then again, in case the player came back from a crash
    scoreboard players operation #r {V} = @s wl.gt
    scoreboard players operation #r {V} %= #20 {V}
    execute if score #r {V} matches 2 run spectate {EYE}
    execute if score @s wl.gad matches 4 if score @s wl.gt matches {G.WATCH}.. run return run function wl:gad/end
    execute if score @s wl.gad matches 4 run return 0
    execute if score @s wl.gt matches 8.. if predicate wl:key_sneak run return run function wl:gad/leave
    execute if score #r {V} matches 10 at {BODY},limit=1] if entity @e[type=#wl:hostile,tag=!wl.pet,distance=..{G.NEAR}] run return run function wl:gad/woken
    # keys
    scoreboard players set #f {V} 0
    execute if predicate wl:key_forward run scoreboard players add #f {V} 1
    execute if predicate wl:key_backward run scoreboard players remove #f {V} 1
    scoreboard players set #t {V} 0
    execute if predicate wl:key_right run scoreboard players add #t {V} 1
    execute if predicate wl:key_left run scoreboard players remove #t {V} 1
    scoreboard players set #up {V} 0
    execute if predicate wl:key_jump run scoreboard players set #up {V} 1
    scoreboard players set #dn {V} 0
    execute if predicate wl:key_sprint run scoreboard players set #dn {V} 1
    execute if score @s wl.gad matches 3 run return run function wl:cam/look
    # a short tap turns a little, holding it turns faster
    execute if score #t {V} matches 0 run scoreboard players set @s wl.gh 0
    execute unless score #t {V} matches 0 run scoreboard players add @s wl.gh 1
    scoreboard players operation #h {V} = @s wl.gh
    scoreboard players set #k {V} {G.TURN['ramp']}
    scoreboard players operation #h {V} /= #k {V}
    scoreboard players add #h {V} 1
    execute if score #h {V} matches {G.TURN['most'] + 1}.. run scoreboard players set #h {V} {G.TURN['most']}
    execute if score #r {V} matches 0 run scoreboard players remove @s wl.bat 1
    execute if score @s wl.bat matches ..0 run return run function wl:gad/empty
    execute if score @s wl.gad matches 1 run return run function wl:rc/drive
    function wl:drone/fly
    """)
    fn("gad/leave", f"function wl:gad/end\n{bar('Back in your body', 'gray')}")
    fn("gad/empty", f"scoreboard players set @s wl.bat 0\nfunction wl:gad/end\n{bar('The battery is empty', 'red')}")
    fn("gad/woken", f"function wl:gad/end\n{bar('Something is next to you!', 'red')}\nplaysound minecraft:entity.zombie.ambient player @s ~ ~ ~ 1 .8")
    fn("gad/end", f"""
    scoreboard players operation #pid {V} = @s wl.pid
    {lines(lambda i: f"execute if score @s wl.gad matches {i + 1} if items entity @s weapon.mainhand {pred(list(GADGETS)[i])} run function wl:gad/battery_{list(GADGETS)[i]}", range(len(GADGETS)))}
    scoreboard players set @s wl.gad 0
    tag @s remove wl.remote
    execute if entity @s[gamemode=spectator] run spectate
    execute as @e[tag=wl.gadget] if score @s wl.pid = #pid {V} run function wl:gad/away
    execute if score @s wl.gm matches 0 run gamemode survival
    execute if score @s wl.gm matches 1 run gamemode creative
    execute if score @s wl.gm matches 2 run gamemode adventure
    execute store result storage wl:gad t.pid int 1 run scoreboard players get @s wl.pid
    function wl:gad/find with storage wl:gad t
    function wl:gad/home with storage wl:gad t
    """)
    # nobody has to see how it falls over
    fn("gad/away", "tp @s ~ -3000 ~\nkill @s")
    fn("gad/find", "$data modify storage wl:gad t set from storage wl:gad p.n$(pid)\n$data remove storage wl:gad p.n$(pid)")
    fn("gad/home", "$execute in $(dim) run tp @s $(x) $(y) $(z) $(yaw) $(pitch)")
    # speed comes and goes one step at a time
    def pace(d): return f"""
    execute if score #f {V} matches 1 if score @s wl.gs matches ..{d['fast'] - 1} run scoreboard players add @s wl.gs 1
    execute if score #f {V} matches -1 if score @s wl.gs matches {1 - d['back']}.. run scoreboard players remove @s wl.gs 1
    execute if score #f {V} matches 0 if score @s wl.gs matches 1.. run scoreboard players remove @s wl.gs 1
    execute if score #f {V} matches 0 if score @s wl.gs matches ..-1 run scoreboard players add @s wl.gs 1
    """
    turn = lambda look: lines(lambda q: f"execute if score #h {V} matches {q[0]} if score #t {V} matches {q[1]} run rotate @s ~{q[0] * q[1]} {look}", [(h, s) for h in range(1, G.TURN["most"] + 1) for s in (1, -1)])
    hud = lambda *t: "title @s actionbar [\"\"," + ",".join(t) + "]"
    BAT = [say("Battery "), '{score:{name:"@s",objective:"wl.bat"},color:"green"}', say(" s   ")]

    # ------------------------------------------------------------ the car: a small invisible pig, the game moves it like the big ones
    fn("rc/drive", f"""
    {pace(CAR)}
    execute unless entity {HULL} run return run function wl:gad/end
    execute if score #up {V} matches 1 if score @s wl.gt matches 10.. run return run function wl:rc/boom
    execute as {EYE} at @s run function wl:rc/turn
    # sine and cosine of where it looks, speed in 1/1000 blocks
    execute store result score #y {V} run data get entity {EYE} Rotation[0] 10
    scoreboard players set #3600 {V} 3600
    scoreboard players operation #y {V} %= #3600 {V}
    execute store result storage wl:gad m.s int 1 run scoreboard players get #y {V}
    scoreboard players add #y {V} 900
    scoreboard players operation #y {V} %= #3600 {V}
    execute store result storage wl:gad m.c int 1 run scoreboard players get #y {V}
    function wl:car/sincos with storage wl:gad m
    scoreboard players operation #s {V} = @s wl.gs
    scoreboard players set #k {V} {round(CAR['step'] * 1000)}
    scoreboard players operation #s {V} *= #k {V}
    # too far away: the signal is gone, only back works
    scoreboard players set #far {V} 0
    execute at {HULL} rotated as {EYE} rotated ~ 0 positioned ^ ^ ^1 unless entity {BODY},distance=..{G.RANGE}] run scoreboard players set #far {V} 1
    execute if score #far {V} matches 1 if score #s {V} matches 1.. run scoreboard players set @s wl.gs 0
    execute if score #far {V} matches 1 if score #s {V} matches 1.. run scoreboard players set #s {V} 0
    scoreboard players operation #sin {V} *= #s {V}
    scoreboard players operation #cos {V} *= #s {V}
    data modify storage wl:gad v set value [0d,0d,0d]
    execute store result storage wl:gad v[0] double -.000001 run scoreboard players get #sin {V}
    execute store result storage wl:gad v[2] double .000001 run scoreboard players get #cos {V}
    data modify storage wl:gad v[1] set from entity {HULL} Motion[1]
    data modify entity {HULL} Motion set from storage wl:gad v
    execute at {HULL} run tp {EYE} ~ ~{CAR['eye']} ~
    execute at {HULL} unless score @s wl.gs matches 0 if predicate wl:one_in_4 run {sound("entity.phantom.flap", ".5", "2")}
    execute if score #far {V} matches 1 run return run {bar("The signal ends here", "red")}
    execute if score #r {V} matches 3 run {hud(*BAT, key("W S A D"), say(" drive   "), key("Space"), T(" BOOM", "red"), say("   "), key("Sneak"), say(" stop"))}
    execute if score #r {V} matches 13 run {hud(*BAT, key("W S A D"), say(" drive   "), key("Space"), T(" BOOM", "red"), say("   "), key("Sneak"), say(" stop"))}
    """)
    fn("rc/turn", turn(CAR["look"]))
    q = {"chance": .25}; w(DP, "data/wl/predicate/one_in_4.json", {"condition": "minecraft:random_chance", **q}); w(DP, f"{OV}/data/wl/predicate/one_in_4.json", {"type": "minecraft:random_chance", **q})
    fn("rc/boom", f"""
    execute at {HULL} run summon minecraft:item_display ~ ~.2 ~ {{Tags:["wl.rcb"]}}
    scoreboard players operation @e[type=minecraft:item_display,tag=wl.rcb] wl.pid = @s wl.pid
    execute unless score @s wl.gm matches 1 if items entity @s weapon.mainhand {pred('rc_car')} run item replace entity @s weapon.mainhand with minecraft:air
    scoreboard players set @s wl.gad 4
    scoreboard players set @s wl.gt 0
    # you still see it for a moment, from a little above
    data remove entity {EYE} item
    execute as {EYE} at @s positioned ^ ^1.4 ^-1.8 if block ~ ~ ~ {PASS} run tp @s ~ ~ ~ ~ 25
    execute as {HULL} run function wl:gad/away
    execute as @e[type=minecraft:item_display,tag=wl.rcb,limit=1] at @s run function wl:bomb/land_rc_car
    """)

    # ------------------------------------------------------------ the drone: the eye itself flies
    fn("drone/fly", f"""
    {pace(DRONE)}
    scoreboard players operation #s {V} = @s wl.gs
    scoreboard players set #bump {V} 0
    scoreboard players set #far {V} 0
    execute as {EYE} at @s run function wl:drone/move
    execute if score #bump {V} matches 1 run scoreboard players set @s wl.gs 0
    execute if score @s wl.gw matches 1.. run scoreboard players remove @s wl.gw 1
    execute if score #up {V} matches 1 if score #dn {V} matches 1 if score @s wl.gw matches 0 run function wl:drone/drop
    execute if score #r {V} matches 0 at {EYE} run {sound("entity.parrot.fly", ".6", "1.9")}
    execute if score #r {V} matches 7 at {EYE} run {sound("entity.parrot.fly", ".6", "1.9")}
    execute if score #r {V} matches 14 at {EYE} run {sound("entity.parrot.fly", ".6", "1.9")}
    execute if score #far {V} matches 1 run return run {bar("The signal ends here", "red")}
    execute store result score #n {V} run clear @s {pred('grenade')} 0
    execute if score #r {V} matches 3 run {hud(*BAT, key("W S A D"), say(" fly   "), key("Space"), say(" up   "), key("Ctrl"), say(" down   "), key("both"), say(" grenade ("), num("#n"), say(")   "), key("Sneak"), say(" stop"))}
    execute if score #r {V} matches 13 run {hud(*BAT, key("W S A D"), say(" fly   "), key("Space"), say(" up   "), key("Ctrl"), say(" down   "), key("both"), say(" grenade ("), num("#n"), say(")   "), key("Sneak"), say(" stop"))}
    """)
    fn("drone/move", turn(DRONE["look"]) + "\n" + lines(lambda s: f"execute if score #s {V} matches {s} at @s rotated ~ 0 positioned ^ ^ ^{round(s * DRONE['step'], 3)} run function wl:drone/step", [s for s in range(-DRONE["back"], DRONE["fast"] + 1) if s]) + f"""
    execute if score #up {V} matches 1 if score #dn {V} matches 0 at @s positioned ~ ~{DRONE['climb']} ~ run function wl:drone/step
    execute if score #dn {V} matches 1 if score #up {V} matches 0 at @s positioned ~ ~-{DRONE['climb']} ~ run function wl:drone/step
    """)
    fn("drone/step", f"""
    execute unless entity {BODY},distance=..{G.RANGE}] run return run scoreboard players set #far {V} 1
    """ + lines(lambda q: f"execute unless block ~{q[0]} ~{q[1]} ~{q[2]} {PASS} run return run scoreboard players set #bump {V} 1", [(a, b, c) for a in (-.3, .3) for b in (-.25, .2) for c in (-.3, .3)]) + """
    tp @s ~ ~ ~
    """)
    fn("drone/drop", f"""
    scoreboard players set @s wl.gw {DRONE['drop']}
    execute unless score @s wl.gm matches 1 unless items entity @s container.* {pred('grenade')} run return run {bar("No grenades in your bag", "red")}
    execute unless score @s wl.gm matches 1 run clear @s {pred('grenade')} 1
    execute at {EYE} positioned ~ ~-.5 ~ run summon minecraft:item_display ~ ~ ~ {{Tags:["wl.bomb","wl.b_grenade","wl.gnew"],teleport_duration:1,item:{{id:"minecraft:music_disc_5",count:1,components:{{"minecraft:item_model":"wl:grenade"}}}},transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[.4f,.4f,.4f]}}}}
    execute as @e[type=minecraft:item_display,tag=wl.gnew] at @s run tp @s ~ ~ ~ ~ 88
    scoreboard players set @e[type=minecraft:item_display,tag=wl.gnew] wl.age {FLY}
    scoreboard players operation @e[type=minecraft:item_display,tag=wl.gnew] wl.pid = @s wl.pid
    tag @e[type=minecraft:item_display,tag=wl.gnew] remove wl.gnew
    execute at {EYE} run {sound("entity.snowball.throw", ".8", ".6")}
    """)

    # ------------------------------------------------------------ security cameras
    CAMS = "@e[type=minecraft:item_display,tag=wl.d_camera,tag=wl.on"
    fn("cam/open", f"""
    # the monitor, tapped by wl.who
    execute if entity {WHO[:-1]},tag=wl.remote] run return 0
    scoreboard players operation #net {V} = @s wl.net
    scoreboard players set #n {V} 0
    execute as {CAMS},distance=..{G.RANGE}] if score @s wl.net = #net {V} run scoreboard players add #n {V} 1
    execute if score #n {V} matches 0 run return run {bar("No camera on these cables. Connect one, it needs 2 W", "yellow", "@a[tag=wl.who]")}
    {sound("block.lever.click", ".6", "1.6")}
    execute as {WHO} at @s run function wl:cam/begin
    """)
    fn("cam/begin", f"""
    scoreboard players set @s wl.gad 3
    scoreboard players operation @s wl.gn = #net {V}
    scoreboard players set @s wl.cam -1
    function wl:gad/begin
    """)
    fn("cam/look", f"""
    scoreboard players operation #net {V} = @s wl.gn
    scoreboard players operation #cur {V} = @s wl.cam
    execute if score @s wl.cam matches -1 run return run function wl:cam/next
    # one press, one camera
    execute if score #t {V} matches 0 run scoreboard players set @s wl.gh 0
    execute unless score #t {V} matches 0 run scoreboard players add @s wl.gh 1
    execute if score @s wl.gh matches 1 if score #t {V} matches 1 run return run function wl:cam/next
    execute if score @s wl.gh matches 1 if score #t {V} matches -1 run return run function wl:cam/last
    # still there and still on?
    scoreboard players set #ok {V} 0
    execute if score #r {V} matches 5 at {BODY},limit=1] as {CAMS},distance=..{G.RANGE + 2}] if score @s wl.id = #cur {V} if score @s wl.net = #net {V} run scoreboard players set #ok {V} 1
    execute if score #r {V} matches 5 if score #ok {V} matches 0 run return run function wl:cam/next
    # it swings from side to side
    scoreboard players add @s wl.gs 1
    execute if score @s wl.gs matches {CAM['time'] // 2 * 3 + CAM['time'] // 2}.. run scoreboard players set @s wl.gs 0
    execute if score @s wl.gs matches {CAM['time'] // 2}..{CAM['time'] // 2 * 3 - 1} as {EYE} at @s run rotate @s ~-{CAM['swing'] * 2 / CAM['time']} ~
    execute unless score @s wl.gs matches {CAM['time'] // 2}..{CAM['time'] // 2 * 3 - 1} as {EYE} at @s run rotate @s ~{CAM['swing'] * 2 / CAM['time']} ~
    execute if score #r {V} matches 3 run function wl:cam/hud
    execute if score #r {V} matches 13 run function wl:cam/hud
    """)
    fn("cam/hud", f"""
    scoreboard players set #n {V} 0
    scoreboard players set #i {V} 0
    execute at {BODY},limit=1] as {CAMS},distance=..{G.RANGE}] if score @s wl.net = #net {V} run scoreboard players add #n {V} 1
    execute at {BODY},limit=1] as {CAMS},distance=..{G.RANGE}] if score @s wl.net = #net {V} if score @s wl.id <= #cur {V} run scoreboard players add #i {V} 1
    {hud(T("REC ", "red"), say("Camera "), num("#i"), say(" of "), num("#n"), say("   "), key("A D"), say(" switch   "), key("Sneak"), say(" stop"))}
    """)
    for f, more, best, far, start in (("next", ">", "<", 2147483647, -1), ("last", "<", ">", -1, 2147483647)):
        look = f"scoreboard players set #best {V} {far}\nexecute at {BODY},limit=1] as {CAMS},distance=..{G.RANGE}] if score @s wl.net = #net {V} if score @s wl.id {more} #cur {V} run scoreboard players operation #best {V} {best} @s wl.id"
        fn(f"cam/{f}", f"""
        {look}
        # that was the last one: start over
        execute if score #best {V} matches {far} run scoreboard players set #cur {V} {start}
        execute if score #cur {V} matches {start} run function wl:cam/{f}_over
        execute if score #best {V} matches {far} run return run function wl:cam/none
        scoreboard players operation @s wl.cam = #best {V}
        scoreboard players set @s wl.gs 0
        playsound minecraft:block.lever.click player @s ~ ~ ~ .5 1.8
        execute at {BODY},limit=1] as {CAMS},distance=..{G.RANGE}] if score @s wl.id = #best {V} at @s rotated ~ 0 positioned ^ ^.2 ^.75 run tp {EYE} ~ ~ ~ ~ {CAM['look']}
        """)
        fn(f"cam/{f}_over", look)
    fn("cam/none", f"function wl:gad/end\n{bar('No camera has power any more', 'red')}")

    # ------------------------------------------------------------ charging: whatever people close to the station carry
    slots = [*(f"hotbar.{i}" for i in range(9)), *(f"inventory.{i}" for i in range(27))]
    fn("gad/charge", "\n".join(f"execute if items entity @s container.* {pred(k)[:-1]},minecraft:damage~{{durability:{{max:{d[2] - 1}}}}}] run function wl:gad/charge_{k}" for k, d in GADGETS.items()))
    for k, d in GADGETS.items(): fn(f"gad/charge_{k}", lines(lambda s: f"execute if items entity @s {s} {pred(k)} run item modify entity @s {s} wl:charge_{k}", slots) + "\nplaysound minecraft:block.beacon.ambient player @s ~ ~ ~ .3 1.9\nparticle minecraft:electric_spark ~ ~1 ~ .3 .4 .3 .05 3")

    # ------------------------------------------------------------ zip lines: drawn like a cable, but nothing else is like one
    ENDS = "@e[type=minecraft:marker,tag=wl.ze"
    fn("zip/tap", f"""
    execute if entity @s[tag=!wl.m] run function wl:power/join
    scoreboard players set #from {V} 0
    scoreboard players operation #from {V} = {WHO} wl.zf
    execute if score #from {V} = @s wl.id run return run function wl:zip/put_away
    execute as @e[type=minecraft:item_display,tag=wl.d_pole,distance=..90] if score @s wl.id = #from {V} run tag @s add wl.other
    execute unless entity @e[type=minecraft:item_display,tag=wl.other,distance=..90] run return run function wl:zip/begin
    function wl:zip/finish
    tag @e[type=minecraft:item_display,tag=wl.other] remove wl.other
    """)
    fn("zip/put_away", f"scoreboard players set @a[tag=wl.who] wl.zf 0\n{bar('Put the line away', 'gray', '@a[tag=wl.who]')}")
    fn("zip/begin", f"scoreboard players operation @a[tag=wl.who] wl.zf = @s wl.id\n{sound('block.lever.click', '.6', '1.4')}\n{bar('Now tap the other pole. Up to ' + str(ZIP['reach']) + ' blocks away, and lower if you want to ride there', 'yellow', '@a[tag=wl.who]')}")
    fn("zip/finish", f"""
    scoreboard players set #cid {V} 0
    execute as {ENDS},distance=..0.4] if score @s wl.to = #from {V} run scoreboard players operation #cid {V} = @s wl.id
    execute if score #cid {V} matches 1.. run return run function wl:zip/take_down
    execute unless entity @e[type=minecraft:item_display,tag=wl.other,distance=..{ZIP['reach']}.01] run return run {bar(f"Too far. A zip line reaches {ZIP['reach']} blocks", "red", "@a[tag=wl.who]")}
    scoreboard players set @a[tag=wl.who] wl.zf 0
    clear @a[tag=wl.who,gamemode=!creative] {pred('zip_line')} 1
    scoreboard players set #zip {V} 1
    function wl:power/draw
    scoreboard players set #zip {V} 0
    {sound("block.anvil.use", ".4", "1.8")}
    {bar("The zip line hangs. Tap the higher pole with an empty hand to ride", "green", "@a[tag=wl.who]")}
    """)
    # power/draw made it like a cable
    fn("zip/turn", f"""
    kill @e[type=minecraft:marker,tag=wl.fresh,tag=wl.bite]
    execute as @e[type=minecraft:item_display,tag=wl.fresh] run data modify entity @s item.components."minecraft:item_model" set value "wl:zip_rope"
    tag @e[type=minecraft:marker,tag=wl.fresh] add wl.ze
    tag @e[tag=wl.fresh] add wl.zip
    tag @e[tag=wl.fresh] remove wl.cab
    tag @e[type=minecraft:marker,tag=wl.fresh] remove wl.end
    tag @e[type=minecraft:marker,tag=wl.fresh] remove wl.main
    """)
    fn("zip/take_down", f"scoreboard players set @a[tag=wl.who] wl.zf 0\nfunction wl:zip/cut\nexecute as {WHO} at @s run give @s {arg('zip_line')}\n{bar('Zip line taken down', 'yellow', '@a[tag=wl.who]')}")
    fn("zip/cut", f"execute as @e[tag=wl.zip] if score @s wl.id = #cid {V} run kill @s")
    fn("zip/lose", f"summon minecraft:item ~ ~ ~ {{PickupDelay:5,Item:{J(stack('zip_line'))}}}\nscoreboard players operation #cid {V} = @s wl.id\nfunction wl:zip/cut")
    hook = P.MACHINES["pole"]["power"]["hook"]; down = round(ZIP["hang"] - (hook - .5), 2)          # from the middle of the pole down to the seat
    # a hand with nothing in it: down the line that goes most the way you look
    fn("zip/ride", f"""
    execute store result score #y {V} run data get entity @s Pos[1] 100
    scoreboard players operation #from {V} = @s wl.id
    execute as {ENDS},distance=..{ZIP['reach'] + 1}] if score @s wl.to = #from {V} run function wl:zip/lower
    execute unless entity {ENDS},tag=wl.cand] run return run {bar("The other end is higher. Ride from up there", "yellow", "@a[tag=wl.who]")}
    execute at {WHO} rotated ~ 0 positioned ^ ^ ^40 run tag {ENDS},tag=wl.cand,limit=1,sort=nearest] add wl.goal
    tag {ENDS}] remove wl.cand
    execute facing entity {ENDS},tag=wl.goal,limit=1] feet positioned ^ ^ ^1 positioned ~ ~-{down} ~ run function wl:zip/seat
    tag {ENDS}] remove wl.goal
    """)
    fn("zip/lower", f"execute store result score #q {V} run data get entity @s Pos[1] 100\nexecute if score #q {V} <= #y {V} run tag @s add wl.cand")
    fn("zip/seat", f"""
    execute unless block ~ ~ ~ {PASS} run return run {bar("No room under the line. Put it up higher, on a few poles", "yellow", "@a[tag=wl.who]")}
    summon minecraft:item_display ~ ~ ~ {{Tags:["wl.zseat","wl.new"],teleport_duration:2}}
    tp @e[type=minecraft:item_display,tag=wl.zseat,tag=wl.new,distance=..1] ~ ~ ~ ~ ~
    scoreboard players set @e[type=minecraft:item_display,tag=wl.zseat,tag=wl.new] wl.age 0
    scoreboard players operation @e[type=minecraft:item_display,tag=wl.zseat,tag=wl.new] wl.to = #from {V}
    ride {WHO} mount @e[type=minecraft:item_display,tag=wl.zseat,tag=wl.new,limit=1]
    tag @e[type=minecraft:item_display,tag=wl.zseat,tag=wl.new] remove wl.new
    {sound("block.chain.place", "1", "1.4")}
    """)
    steps = range(ZIP["start"], ZIP["fast"] + 1)
    fn("zip/fly", f"""
    scoreboard players add @s wl.age 1
    scoreboard players set #ok {V} 0
    execute on passengers run scoreboard players set #ok {V} 1
    execute if score #ok {V} matches 0 run return run kill @s
    scoreboard players operation #from {V} = @s wl.to
    scoreboard players set #ok {V} 0
    execute positioned ~ ~{down} ~ as {ENDS},distance=..1.7] if score @s wl.to = #from {V} run scoreboard players set #ok {V} 1
    execute if score #ok {V} matches 1 run return run function wl:zip/off
    execute positioned ^ ^ ^.9 unless block ~ ~ ~ {PASS} run return run function wl:zip/off
    """ + lines(lambda s: f"execute if score @s wl.age matches {'' if s == ZIP['start'] else (s - ZIP['start']) * 2}..{'' if s == ZIP['fast'] else (s - ZIP['start']) * 2 + 1} run tp @s ^ ^ ^{round(s * ZIP['step'], 3)}", steps) + f"""
    execute if predicate wl:one_in_4 run {sound("block.chain.step", ".7", "1.8")}
    """)
    fn("zip/off", f"""
    execute on passengers run tag @s add wl.zoff
    execute on passengers run effect give @s minecraft:slow_falling 2 0 true
    ride @a[tag=wl.zoff,limit=1] dismount
    tp @a[tag=wl.zoff,limit=1] ~ ~ ~
    tag @a[tag=wl.zoff] remove wl.zoff
    {sound("block.chain.break", "1", "1.2")}
    kill @s
    """)
    fn("kit_gadgets", "# testing: gadgets and what they need\n" + lines(lambda q: f"give @s {arg(q[0])} {q[1]}", G.KIT.items()))
    model, put = B["MODEL"], B["PUT"]
    put("rc_car_model", model(G.RC_CAR)); put("drone_model", model(G.DRONE_SHAPE)); put("zip_rope", model([(a, b, "shiny") for a, b, _ in P.CABLE]))
