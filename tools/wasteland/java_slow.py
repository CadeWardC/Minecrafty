"""Java: slower aiming, for whoever turns it on with /trigger wl.slow_aim. No pack can touch the mouse sensitivity of a player, so this
turns the view back by a part of what the mouse did, 20 times a second. It is off by default, because that can look a little shaky."""
LESS = 40                                                 # percent less
def build(B):
    fn, T = B["fn"], B["T"]; V = "wl.v"
    fn("gun/slow_load", "scoreboard objectives add wl.slow_aim trigger\n" + "\n".join(f"scoreboard objectives add wl.{o} dummy" for o in ("slow", "slw", *(q + a for a in "xy" for q in ("sl", "ss", "sc", "sr")))))
    fn("gun/slow_tick", """
    scoreboard players enable @a wl.slow_aim
    execute as @a[scores={wl.slow_aim=1..}] run function wl:gun/slow_switch
    scoreboard players set @a[scores={wl.slw=1,wl.aim=0}] wl.slw 0
    execute as @a[scores={wl.slow=1,wl.aim=1}] unless items entity @s weapon.mainhand minecraft:spyglass at @s run function wl:gun/slow
    """)
    fn("gun/slow_switch", f"""
    scoreboard players set @s wl.slow_aim 0
    scoreboard players add @s wl.slow 1
    execute if score @s wl.slow matches 2.. run scoreboard players set @s wl.slow 0
    execute if score @s wl.slow matches 1 run title @s actionbar {T(f"Slow aim is on: {LESS}% slower while you aim", "green")}
    execute if score @s wl.slow matches 0 run title @s actionbar {T("Slow aim is off", "yellow")}
    """)
    # sl = where the view was, ss = how far it went since the aiming began, sc = how much of that was turned back, sr = recoil. In hundredths of a degree
    axis = lambda a, i: f"""
    execute store result score #{a} {V} run data get entity @s Rotation[{i}] 100
    scoreboard players operation #d {V} = #{a} {V}
    scoreboard players operation #d {V} -= @s wl.sl{a}
    scoreboard players operation @s wl.sl{a} = #{a} {V}
    execute if score #d {V} matches 18000.. run scoreboard players remove #d {V} 36000
    execute if score #d {V} matches ..-18000 run scoreboard players add #d {V} 36000
    scoreboard players operation @s wl.ss{a} += #d {V}
    scoreboard players operation #m {V} = @s wl.ss{a}
    scoreboard players operation #m {V} -= @s wl.sc{a}
    scoreboard players operation #m {V} -= @s wl.sr{a}
    scoreboard players operation #m {V} *= #less {V}
    scoreboard players operation #m {V} /= #100 {V}
    scoreboard players operation #s{a} {V} = #m {V}
    scoreboard players operation #s{a} {V} -= @s wl.sc{a}
    scoreboard players operation @s wl.sc{a} = #m {V}
    execute store result storage wl:gun s{a}.{a} double .01 run scoreboard players get #s{a} {V}
    """
    fn("gun/slow", f"""
    execute unless score @s wl.slw matches 1 run return run function wl:gun/slow_begin
    scoreboard players set #less {V} -{LESS}
    scoreboard players set #100 {V} 100
    """ + axis("x", 0) + axis("y", 1) + f"""
    data modify storage wl:gun sx.y set from storage wl:gun sy.y
    execute if score #sx {V} matches 0 if score #sy {V} matches 0 run return 0
    function wl:gun/slow_turn with storage wl:gun sx
    """)
    fn("gun/slow_turn", "$rotate @s ~$(x) ~$(y)")
    fn("gun/slow_begin", "scoreboard players set @s wl.slw 1\n" + "\n".join(f"execute store result score @s wl.sl{a} run data get entity @s Rotation[{i}] 100\n" + "\n".join(f"scoreboard players set @s wl.{q}{a} 0" for q in ("ss", "sc", "sr")) for i, a in enumerate("xy")))
    # the kick of a gun is not the player's hand: it stays as it is
    fn("gun/slow_kick", "\n".join(f"execute store result score #d {V} run data get storage wl:gun r.{k} 100\nscoreboard players operation @s wl.sr{a} += #d {V}" for a, k in (("x", "y"), ("y", "p"))))
