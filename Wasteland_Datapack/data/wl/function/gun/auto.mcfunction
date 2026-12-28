execute if score @s wl.spin matches ..14 run scoreboard players add @s wl.spin 1
execute if score @s wl.cd matches 1.. run return 0
function wl:gun/read
execute if score #auto wl.v matches 0 run return run scoreboard players set @s wl.auto 0
execute if score #own wl.v matches 2 unless score @s wl.spin matches 14.. run return 0
function wl:gun/try_fire
execute if score @s wl.auto matches 1 if score @s wl.burst matches 1.. run function wl:gun/burst
