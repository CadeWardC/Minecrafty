execute if score @s wl.cd matches 1.. run return 0
execute if score @s wl.rl matches 1.. if score #shells wl.v matches 0 run return 0
execute if score @s wl.rl matches 1.. if score #ammo wl.v matches ..0 run return 0
scoreboard players set @s wl.rl 0
execute if score #ammo wl.v matches ..0 run return run function wl:gun/dry
function wl:gun/fire with storage wl:gun s
