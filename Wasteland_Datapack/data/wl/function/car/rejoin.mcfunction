# whoever left the game in a car took their seat with them. The car has a new one by now
scoreboard players set @s wl.quit 0
scoreboard players set #up wl.v 0
execute on vehicle if entity @s[tag=wl.seat] run scoreboard players set #up wl.v 1
execute on vehicle if entity @s[tag=wl.seat] run kill @s
ride @s dismount
attribute @s minecraft:camera_distance modifier remove wl:ride
tag @s remove wl.ride
tag @s remove wl.hush
# up in the air? Then with a parachute
execute if score #up wl.v matches 1 unless entity @s[gamemode=spectator] at @s if block ~ ~-1 ~ #wl:walk_through if block ~ ~-2 ~ #wl:walk_through if block ~ ~-3 ~ #wl:walk_through run function wl:car/chute
