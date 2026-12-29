scoreboard players add #raid wl.v 1
execute if score #raid wl.v matches 20.. run scoreboard players set #raid wl.v 0
execute if score #raid wl.v matches 3 run function wl:haven/second
execute if score #raid wl.v matches 7 run function wl:raid/second
execute if score #raid wl.v matches 9 as @e[type=minecraft:skeleton,tag=wl.raider] at @s run function wl:raider/think
execute if score #raid wl.v matches 19 as @e[type=minecraft:skeleton,tag=wl.raider] at @s run function wl:raider/think
execute as @a[tag=wl.safe] at @s as @e[type=minecraft:interaction,tag=wl.shop,distance=..8] if data entity @s interaction at @s run function wl:trade/clicked
execute if score #drop wl.v matches 2 as @e[type=minecraft:item_display,tag=wl.crate] at @s run function wl:drop/fall
execute if score #hunter wl.v matches 1.. as @e[type=minecraft:item_display,tag=wl.hdisp] at @s run function wl:hunter/tick
execute if score #raid wl.v matches 1 as @e[type=minecraft:interaction,tag=wl.talk] if data entity @s interaction at @s run function wl:survivor/clicked
execute if score #raid wl.v matches 6 as @e[type=minecraft:interaction,tag=wl.talk] if data entity @s interaction at @s run function wl:survivor/clicked
execute if score #raid wl.v matches 11 as @e[type=minecraft:interaction,tag=wl.talk] if data entity @s interaction at @s run function wl:survivor/clicked
execute if score #raid wl.v matches 16 as @e[type=minecraft:interaction,tag=wl.talk] if data entity @s interaction at @s run function wl:survivor/clicked
execute if score #raid wl.v matches 5 as @e[type=minecraft:mannequin,tag=wl.survivor] at @s if entity @a[distance=..48] run function wl:survivor/think
execute if score #raid wl.v matches 15 as @e[type=minecraft:mannequin,tag=wl.survivor] at @s if entity @a[distance=..48] run function wl:survivor/think
execute if score #raid wl.v matches 12 as @e[type=minecraft:interaction,tag=wl.talk] at @s unless entity @e[type=minecraft:mannequin,tag=wl.survivor,distance=..1] run kill @s
