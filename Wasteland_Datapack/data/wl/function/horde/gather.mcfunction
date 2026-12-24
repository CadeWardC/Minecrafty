# no more than 60 zombies around one player and 250 in the world, or a server would crawl
scoreboard players set #room wl.v 60
execute store result score #near wl.v if entity @e[type=#wl:diggers,distance=..64]
scoreboard players operation #room wl.v -= #near wl.v
scoreboard players operation #n wl.v < #room wl.v
scoreboard players set #room wl.v 250
execute store result score #near wl.v if entity @e[type=#wl:diggers]
scoreboard players operation #room wl.v -= #near wl.v
scoreboard players operation #n wl.v < #room wl.v
execute if score #n wl.v matches ..0 run return 0
tag @s add wl.hunted
execute store result storage wl:mob h.yaw int 1 run random value 0..359
execute store result storage wl:mob h.far int 1 run scoreboard players get #far wl.v
function wl:horde/spot with storage wl:mob h
tag @s remove wl.hunted
