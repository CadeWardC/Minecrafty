execute if score #dug wl.v matches 1 run return 0
execute if block ~ ~ ~ #wl:walk_through run return 0
execute if block ~ ~1 ~ minecraft:gray_carpet align xyz positioned ~.5 ~1.5 ~.5 if entity @e[type=minecraft:item_display,tag=wl.d_wire,distance=..0.4] run return 0
execute if block ~ ~ ~ #wl:unbreakable align xyz positioned ~.5 ~.5 ~.5 unless entity @e[type=minecraft:item_display,tag=wl.d_fence,distance=..0.4] unless entity @e[type=minecraft:item_display,tag=wl.d_gate,distance=..0.4] run return 0
execute if entity @s[tag=wl.bomber,tag=!wl.boomed] run return run function wl:mob/bomber_stuck
scoreboard players set #dug wl.v 1
execute align xyz positioned ~.5 ~.5 ~.5 run function wl:mob/hit_block
