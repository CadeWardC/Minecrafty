execute if entity @s[tag=wl.seen] run return 0
tag @s add wl.seen
scoreboard players operation @s wl.net = #net wl.v
# an open switch belongs to the first side that finds it and lets nothing through
execute if entity @s[tag=wl.d_switch,tag=!wl.on] run return 0
# so does a sensor that sees nothing
execute if entity @s[tag=wl.d_tripwire,tag=!wl.on] run return 0
execute if entity @s[tag=wl.d_motion,tag=!wl.on] run return 0
execute as @e[type=minecraft:marker,tag=wl.end,distance=..0.4] run function wl:power/hop with entity @s data
execute if entity @s[tag=wl.line] run return run function wl:power/line
execute if entity @s[tag=wl.d_pole] positioned ~ ~1 ~ as @e[type=minecraft:item_display,tag=wl.d_pole,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
execute if entity @s[tag=wl.d_pole] positioned ~ ~-1 ~ as @e[type=minecraft:item_display,tag=wl.d_pole,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
execute if entity @s[tag=wl.d_fence] positioned ~1 ~ ~ as @e[type=minecraft:item_display,tag=wl.d_fence,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
execute if entity @s[tag=wl.d_fence] positioned ~-1 ~ ~ as @e[type=minecraft:item_display,tag=wl.d_fence,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
execute if entity @s[tag=wl.d_fence] positioned ~ ~1 ~ as @e[type=minecraft:item_display,tag=wl.d_fence,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
execute if entity @s[tag=wl.d_fence] positioned ~ ~-1 ~ as @e[type=minecraft:item_display,tag=wl.d_fence,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
execute if entity @s[tag=wl.d_fence] positioned ~ ~ ~1 as @e[type=minecraft:item_display,tag=wl.d_fence,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
execute if entity @s[tag=wl.d_fence] positioned ~ ~ ~-1 as @e[type=minecraft:item_display,tag=wl.d_fence,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
execute if entity @s[tag=wl.d_tripwire] positioned ~1 ~ ~ as @e[type=minecraft:item_display,tag=wl.d_tripwire,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
execute if entity @s[tag=wl.d_tripwire] positioned ~-1 ~ ~ as @e[type=minecraft:item_display,tag=wl.d_tripwire,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
execute if entity @s[tag=wl.d_tripwire] positioned ~ ~1 ~ as @e[type=minecraft:item_display,tag=wl.d_tripwire,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
execute if entity @s[tag=wl.d_tripwire] positioned ~ ~-1 ~ as @e[type=minecraft:item_display,tag=wl.d_tripwire,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
execute if entity @s[tag=wl.d_tripwire] positioned ~ ~ ~1 as @e[type=minecraft:item_display,tag=wl.d_tripwire,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
execute if entity @s[tag=wl.d_tripwire] positioned ~ ~ ~-1 as @e[type=minecraft:item_display,tag=wl.d_tripwire,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
execute if entity @s[tag=wl.d_gate] positioned ~1 ~ ~ as @e[type=minecraft:item_display,tag=wl.d_gate,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
execute if entity @s[tag=wl.d_gate] positioned ~-1 ~ ~ as @e[type=minecraft:item_display,tag=wl.d_gate,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
execute if entity @s[tag=wl.d_gate] positioned ~ ~1 ~ as @e[type=minecraft:item_display,tag=wl.d_gate,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
execute if entity @s[tag=wl.d_gate] positioned ~ ~-1 ~ as @e[type=minecraft:item_display,tag=wl.d_gate,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
execute if entity @s[tag=wl.d_gate] positioned ~ ~ ~1 as @e[type=minecraft:item_display,tag=wl.d_gate,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
execute if entity @s[tag=wl.d_gate] positioned ~ ~ ~-1 as @e[type=minecraft:item_display,tag=wl.d_gate,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood
