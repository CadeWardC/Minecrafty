scoreboard players remove #h_left wl.v 1
scoreboard players remove #h_seen wl.v 1
scoreboard players set #h_smoke wl.v 0
execute as @e[type=minecraft:ravager,tag=wl.hunter] store result score #h_hp wl.v run data get entity @s Health
execute if score #h_hp wl.v matches ..84 run scoreboard players set #h_smoke wl.v 1
execute if score #hunter wl.v matches 1 if score #h_seen wl.v matches ..0 run function wl:hunter/bored
execute if score #hunter wl.v matches 1 if score #h_left wl.v matches ..0 run function wl:hunter/bored
execute if score #hunter wl.v matches 2 if score #h_left wl.v matches ..0 as @e[type=minecraft:item_display,tag=wl.hdisp] at @s run return run function wl:hunter/gone
# flown out of the loaded world
execute if entity @e[type=minecraft:item_display,tag=wl.hdisp] run return run scoreboard players set #h_lost wl.v 0
scoreboard players add #h_lost wl.v 1
execute if score #h_lost wl.v matches 20.. run scoreboard players set #hunter wl.v 0
