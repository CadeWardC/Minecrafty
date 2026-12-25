advancement revoke @s only wl:made/bench_gunpowder
execute unless entity @e[type=interaction,tag=wl.b_workbench,distance=..9] run return run function wl:made/bench_gunpowder_no
scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 1 run function wl:made/bench_gunpowder_back
execute if score #lucky wl.v matches 1 run title @s actionbar {"text": "You kept the materials", "color": "green"}
execute if entity @e[type=item_display,tag=wl.d_power_bench,tag=wl.on,distance=..8] run give @s minecraft:gunpowder 3
scoreboard players set #xp wl.v 2
function wl:skill/gain_mechanics
