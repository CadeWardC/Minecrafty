scoreboard players set #best wl.v 2147483647
execute at @e[type=minecraft:mannequin,tag=wl.my,limit=1] as @e[type=minecraft:item_display,tag=wl.d_camera,tag=wl.on,distance=..64] if score @s wl.net = #net wl.v if score @s wl.id > #cur wl.v run scoreboard players operation #best wl.v < @s wl.id
# that was the last one: start over
execute if score #best wl.v matches 2147483647 run scoreboard players set #cur wl.v -1
execute if score #cur wl.v matches -1 run function wl:cam/next_over
execute if score #best wl.v matches 2147483647 run return run function wl:cam/none
scoreboard players operation @s wl.cam = #best wl.v
scoreboard players set @s wl.gs 0
playsound minecraft:block.lever.click player @s ~ ~ ~ .5 1.8
execute at @e[type=minecraft:mannequin,tag=wl.my,limit=1] as @e[type=minecraft:item_display,tag=wl.d_camera,tag=wl.on,distance=..64] if score @s wl.id = #best wl.v at @s rotated ~ 0 positioned ^ ^.2 ^.75 run tp @e[type=minecraft:item_display,tag=wl.my,limit=1] ~ ~ ~ ~ 15
