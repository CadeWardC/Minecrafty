scoreboard players set #s wl.v 0
execute if score @s wl.hp matches ..75 run scoreboard players set #s wl.v 1
execute if score @s wl.hp matches ..50 run scoreboard players set #s wl.v 2
execute if score @s wl.hp matches ..25 run scoreboard players set #s wl.v 3
data modify entity @e[type=minecraft:item_display,tag=wl.shell,distance=..1.1,limit=1,sort=nearest] item.components."minecraft:item_model" set value "wl:turret"
execute if score #s wl.v matches 1 run data modify entity @e[type=minecraft:item_display,tag=wl.shell,distance=..1.1,limit=1,sort=nearest] item.components."minecraft:item_model" set value "wl:turret_1"
execute if score #s wl.v matches 2 run data modify entity @e[type=minecraft:item_display,tag=wl.shell,distance=..1.1,limit=1,sort=nearest] item.components."minecraft:item_model" set value "wl:turret_2"
execute if score #s wl.v matches 3 run data modify entity @e[type=minecraft:item_display,tag=wl.shell,distance=..1.1,limit=1,sort=nearest] item.components."minecraft:item_model" set value "wl:turret_3"
