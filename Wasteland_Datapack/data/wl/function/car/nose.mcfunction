execute store result storage wl:car y.yaw float .1 run scoreboard players get @s wl.yaw
data modify storage wl:car y.pit set value 0f
execute if entity @s[tag=wl.plane] store result storage wl:car y.pit float .1 run scoreboard players get @s wl.pit
# coming in to land the nose may point down: how hard it touches the ground is up to car/touch
execute if entity @s[tag=wl.plane] if score @s wl.pit matches 51.. run data modify storage wl:car y.pit set value 5f
execute if entity @s[tag=wl.t_bike] run scoreboard players set #a wl.v 1300
execute if entity @s[tag=wl.t_buggy] run scoreboard players set #a wl.v 1700
execute if entity @s[tag=wl.t_muscle] run scoreboard players set #a wl.v 2100
execute if entity @s[tag=wl.t_truck] run scoreboard players set #a wl.v 2150
execute if entity @s[tag=wl.t_van] run scoreboard players set #a wl.v 2600
execute if entity @s[tag=wl.t_armored] run scoreboard players set #a wl.v 2750
execute if entity @s[tag=wl.t_miner] run scoreboard players set #a wl.v 1750
execute if entity @s[tag=wl.t_ebike] run scoreboard players set #a wl.v 1300
execute if entity @s[tag=wl.t_ecar] run scoreboard players set #a wl.v 2100
execute if entity @s[tag=wl.t_heli] run scoreboard players set #a wl.v 2100
execute if entity @s[tag=wl.t_chopper] run scoreboard players set #a wl.v 3000
execute if entity @s[tag=wl.t_plane] run scoreboard players set #a wl.v 3000
execute if entity @s[tag=wl.t_cargo] run scoreboard players set #a wl.v 4800
scoreboard players operation #a wl.v += @s wl.spd
execute store result storage wl:car y.far double .001 run scoreboard players get #a wl.v
execute if entity @s[tag=wl.t_bike] run function wl:car/nose_bike with storage wl:car y
execute if entity @s[tag=wl.t_buggy] run function wl:car/nose_buggy with storage wl:car y
execute if entity @s[tag=wl.t_muscle] run function wl:car/nose_muscle with storage wl:car y
execute if entity @s[tag=wl.t_truck] run function wl:car/nose_truck with storage wl:car y
execute if entity @s[tag=wl.t_van] run function wl:car/nose_van with storage wl:car y
execute if entity @s[tag=wl.t_armored] run function wl:car/nose_armored with storage wl:car y
execute if entity @s[tag=wl.t_miner] run function wl:car/nose_miner with storage wl:car y
execute if entity @s[tag=wl.t_ebike] run function wl:car/nose_ebike with storage wl:car y
execute if entity @s[tag=wl.t_ecar] run function wl:car/nose_ecar with storage wl:car y
execute if entity @s[tag=wl.t_heli] run function wl:car/nose_heli with storage wl:car y
execute if entity @s[tag=wl.t_chopper] run function wl:car/nose_chopper with storage wl:car y
execute if entity @s[tag=wl.t_plane] run function wl:car/nose_plane with storage wl:car y
execute if entity @s[tag=wl.t_cargo] run function wl:car/nose_cargo with storage wl:car y
