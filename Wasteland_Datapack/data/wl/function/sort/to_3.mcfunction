execute if entity @e[type=minecraft:item_display,tag=wl.sorts,distance=..0.1,limit=1] as @e[type=minecraft:item_display,tag=wl.sorts,distance=..0.1,limit=1] at @s run return run function wl:sort/into_3
execute if entity @e[type=minecraft:item_display,tag=wl.d_turret,distance=..0.1,limit=1] unless data storage wl:sort {k:"ammo_pistol"} run return 0
execute if block ~ ~ ~ #wl:boxes unless entity @e[type=minecraft:interaction,tag=wl.bench,distance=..0.6] run return run function wl:sort/insert
execute if entity @e[type=minecraft:item_display,tag=wl.belt,distance=..0.1,limit=1] positioned ~-0.25 ~ ~-0 if entity @e[type=minecraft:item,tag=!wl.moved,distance=..0.4] run return 0
execute unless block ~ ~ ~ #wl:walk_through unless block ~ ~ ~ minecraft:petrified_oak_slab run return 0
scoreboard players set #ok wl.v 1
execute positioned ~-0.25 ~ ~-0 positioned ~ ~.05 ~ run tp @e[type=minecraft:item,tag=wl.moved,limit=1] ~ ~ ~
data modify entity @e[type=minecraft:item,tag=wl.moved,limit=1] Motion set value [0.12d,.02d,0d]
tag @e[type=minecraft:item,tag=wl.moved,limit=1] remove wl.jam
