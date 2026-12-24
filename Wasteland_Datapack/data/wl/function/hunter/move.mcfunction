# round and round, not too close and not too far
scoreboard players set #band wl.v 0
scoreboard players set #went wl.v 0
execute if entity @e[type=minecraft:player,tag=wl.hprey,distance=..19] run scoreboard players set #band wl.v 0
execute if entity @e[type=minecraft:player,tag=wl.hprey,distance=19..25] run scoreboard players set #band wl.v 1
execute if entity @e[type=minecraft:player,tag=wl.hprey,distance=25..34] run scoreboard players set #band wl.v 2
execute if entity @e[type=minecraft:player,tag=wl.hprey,distance=34..] run scoreboard players set #band wl.v 3
execute if score #went wl.v matches 0 if score #h_side wl.v matches 1 if score #band wl.v matches 0 positioned ^0.338 ^ ^-0.293 run function wl:hunter/go
execute if score #went wl.v matches 0 if score #h_side wl.v matches 1 if score #band wl.v matches 1 positioned ^0.45 ^ ^0.0 run function wl:hunter/go
execute if score #went wl.v matches 0 if score #h_side wl.v matches 1 if score #band wl.v matches 2 positioned ^0.27 ^ ^0.36 run function wl:hunter/go
execute if score #went wl.v matches 0 if score #h_side wl.v matches 1 if score #band wl.v matches 3 positioned ^0.068 ^ ^0.446 run function wl:hunter/go
execute if score #went wl.v matches 0 if score #h_side wl.v matches -1 if score #band wl.v matches 0 positioned ^-0.338 ^ ^-0.293 run function wl:hunter/go
execute if score #went wl.v matches 0 if score #h_side wl.v matches -1 if score #band wl.v matches 1 positioned ^-0.45 ^ ^0.0 run function wl:hunter/go
execute if score #went wl.v matches 0 if score #h_side wl.v matches -1 if score #band wl.v matches 2 positioned ^-0.27 ^ ^0.36 run function wl:hunter/go
execute if score #went wl.v matches 0 if score #h_side wl.v matches -1 if score #band wl.v matches 3 positioned ^-0.068 ^ ^0.446 run function wl:hunter/go
