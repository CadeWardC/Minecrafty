tag @s remove wl.ride
tag @s remove wl.hush
attribute @s minecraft:camera_distance modifier remove wl:ride
execute if entity @s[gamemode=spectator] run return 0
scoreboard players set #out wl.v 0
tag @s add wl.who
execute at @e[type=minecraft:item_display,tag=wl.body,distance=..5,limit=1,sort=nearest] run function wl:car/way_out
execute if score #out wl.v matches 0 if entity @e[type=minecraft:pig,tag=wl.up,distance=..7] run function wl:car/chute
tag @s remove wl.who
