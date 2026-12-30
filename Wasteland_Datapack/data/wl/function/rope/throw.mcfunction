tag @s remove wl.swing
scoreboard players set @s wl.pw 2
execute unless entity @a[tag=wl.prey,tag=!wl.roped,distance=4..16] run return 0
scoreboard players set #sight wl.v 0
execute as @a[tag=wl.prey,limit=1] on vehicle run scoreboard players set #sight wl.v 2
execute if score #sight wl.v matches 2 run return 0
scoreboard players set #left wl.v 32
execute anchored eyes positioned ^ ^ ^ facing entity @a[tag=wl.prey,limit=1] eyes run function wl:mob/sight
execute if score #sight wl.v matches 0 run return 0
scoreboard players set @s wl.pw 12
scoreboard players add #rope wl.v 1
scoreboard players operation @s wl.rope = #rope wl.v
scoreboard players operation @a[tag=wl.prey,limit=1] wl.rope = #rope wl.v
scoreboard players set @s wl.held 3
scoreboard players set @a[tag=wl.prey,limit=1] wl.held 3
tag @s add wl.roping
tag @a[tag=wl.prey,limit=1] add wl.roped
attribute @s minecraft:movement_speed modifier remove wl:rope
attribute @s minecraft:movement_speed modifier add wl:rope -1 add_multiplied_total
playsound minecraft:entity.fishing_bobber.retrieve hostile @a ~ ~ ~ 1.5 .6
execute at @a[tag=wl.prey,limit=1] run playsound minecraft:item.lead.tied hostile @a ~ ~ ~ 1 .8
title @a[tag=wl.prey,limit=1] actionbar {"text": "Roped! Shoot the Roper, or get behind something", "color": "red"}
summon minecraft:item_display ~ ~ ~ {Tags:["wl.rope","wl.new"],item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:rope_line"}},item_display:"none",view_range:2f}
execute as @e[type=minecraft:item_display,tag=wl.rope,tag=wl.new,distance=..1,limit=1] run function wl:rope/new
