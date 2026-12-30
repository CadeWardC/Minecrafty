execute store result storage wl:car y.yaw float .1 run scoreboard players get @s wl.yaw
execute store result storage wl:car y.pit float .1 run scoreboard players get @s wl.pit
execute if entity @s[tag=wl.t_bike] run function wl:car/sync_bike with storage wl:car y
execute if entity @s[tag=wl.t_buggy] run function wl:car/sync_buggy with storage wl:car y
execute if entity @s[tag=wl.t_muscle] run function wl:car/sync_muscle with storage wl:car y
execute if entity @s[tag=wl.t_truck] run function wl:car/sync_truck with storage wl:car y
execute if entity @s[tag=wl.t_van] run function wl:car/sync_van with storage wl:car y
execute if entity @s[tag=wl.t_armored] run function wl:car/sync_armored with storage wl:car y
execute if entity @s[tag=wl.t_miner] run function wl:car/sync_miner with storage wl:car y
execute if entity @s[tag=wl.t_ebike] run function wl:car/sync_ebike with storage wl:car y
execute if entity @s[tag=wl.t_ecar] run function wl:car/sync_ecar with storage wl:car y
execute if entity @s[tag=wl.t_heli] run function wl:car/sync_heli with storage wl:car y
execute if entity @s[tag=wl.t_chopper] run function wl:car/sync_chopper with storage wl:car y
execute if entity @s[tag=wl.t_plane] run function wl:car/sync_plane with storage wl:car y
execute if entity @s[tag=wl.t_cargo] run function wl:car/sync_cargo with storage wl:car y
