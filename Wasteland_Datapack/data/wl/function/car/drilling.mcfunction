execute if entity @s[tag=wl.slow] if score #max wl.v matches 63.. run scoreboard players set #max wl.v 62
execute if score #max wl.v matches 113.. run scoreboard players set #max wl.v 112
execute if score @s wl.spd > #max wl.v run scoreboard players operation @s wl.spd = #max wl.v
scoreboard players add @s wl.bit 1
execute if score @s wl.bit matches 8.. run scoreboard players set @s wl.bit 0
execute if score @s wl.bit matches 0 as @e[tag=wl.me,tag=wl.body,distance=..12] run data modify entity @s item.components."minecraft:item_model" set value "wl:miner"
execute if score @s wl.bit matches 2 as @e[tag=wl.me,tag=wl.body,distance=..12] run data modify entity @s item.components."minecraft:item_model" set value "wl:miner_d1"
execute if score @s wl.bit matches 4 as @e[tag=wl.me,tag=wl.body,distance=..12] run data modify entity @s item.components."minecraft:item_model" set value "wl:miner_d2"
execute if score @s wl.bit matches 6 as @e[tag=wl.me,tag=wl.body,distance=..12] run data modify entity @s item.components."minecraft:item_model" set value "wl:miner_d3"
