scoreboard players set #s wl.v 0
execute if score @s wl.hp matches ..45 run scoreboard players set #s wl.v 1
execute if score @s wl.hp matches ..30 run scoreboard players set #s wl.v 2
execute if score @s wl.hp matches ..15 run scoreboard players set #s wl.v 3
data modify entity @s item.components."minecraft:item_model" set value "wl:barricade_wood"
execute if score #s wl.v matches 1 run data modify entity @s item.components."minecraft:item_model" set value "wl:barricade_wood_1"
execute if score #s wl.v matches 2 run data modify entity @s item.components."minecraft:item_model" set value "wl:barricade_wood_2"
execute if score #s wl.v matches 3 run data modify entity @s item.components."minecraft:item_model" set value "wl:barricade_wood_3"
