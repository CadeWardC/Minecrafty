scoreboard players set #s wl.v 0
execute if score @s wl.hp matches ..60 run scoreboard players set #s wl.v 1
execute if score @s wl.hp matches ..40 run scoreboard players set #s wl.v 2
execute if score @s wl.hp matches ..20 run scoreboard players set #s wl.v 3
execute if entity @s[tag=wl.on] if score #s wl.v matches 0 run data modify entity @s item.components."minecraft:item_model" set value "wl:power_bench_on"
execute if entity @s[tag=wl.on] if score #s wl.v matches 1 run data modify entity @s item.components."minecraft:item_model" set value "wl:power_bench_on_1"
execute if entity @s[tag=wl.on] if score #s wl.v matches 2 run data modify entity @s item.components."minecraft:item_model" set value "wl:power_bench_on_2"
execute if entity @s[tag=wl.on] if score #s wl.v matches 3 run data modify entity @s item.components."minecraft:item_model" set value "wl:power_bench_on_3"
execute if entity @s[tag=!wl.on] if score #s wl.v matches 0 run data modify entity @s item.components."minecraft:item_model" set value "wl:power_bench"
execute if entity @s[tag=!wl.on] if score #s wl.v matches 1 run data modify entity @s item.components."minecraft:item_model" set value "wl:power_bench_1"
execute if entity @s[tag=!wl.on] if score #s wl.v matches 2 run data modify entity @s item.components."minecraft:item_model" set value "wl:power_bench_2"
execute if entity @s[tag=!wl.on] if score #s wl.v matches 3 run data modify entity @s item.components."minecraft:item_model" set value "wl:power_bench_3"
