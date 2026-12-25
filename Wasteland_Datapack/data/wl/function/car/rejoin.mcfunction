# whoever left the game in a car took their seat with them. The car has a new one by now
scoreboard players set @s wl.quit 0
execute on vehicle if entity @s[tag=wl.seat] run kill @s
ride @s dismount
attribute @s minecraft:camera_distance modifier remove wl:ride
tag @s remove wl.ride
tag @s remove wl.hush
