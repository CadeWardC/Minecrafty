scoreboard players set #best wl.v 2147483647
execute at @e[type=minecraft:mannequin,tag=wl.my,limit=1] as @e[type=minecraft:item_display,tag=wl.d_camera,tag=wl.on,distance=..64] if score @s wl.net = #net wl.v if score @s wl.id > #cur wl.v run scoreboard players operation #best wl.v < @s wl.id
