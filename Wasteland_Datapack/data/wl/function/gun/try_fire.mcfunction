# empty: whatever was hit, the gun reloads, also right after its last shot
execute if score #ammo wl.v matches ..0 if score @s wl.rl matches 1.. run return 0
execute if score #ammo wl.v matches ..0 run return run function wl:gun/dry
execute if score @s wl.cd matches 1..20 if score #auto wl.v matches 0 run scoreboard players set @s wl.q 1
execute if score @s wl.cd matches 1.. run return 0
scoreboard players set @s wl.q 0
# there is something in it, so it fires, also in the middle of a reload
execute if score @s wl.rl matches 1.. run function wl:gun/reload_end
execute if score #own wl.v matches 1 run return run function wl:gun/rocket
function wl:gun/fire with storage wl:gun s
