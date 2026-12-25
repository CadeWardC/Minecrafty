scoreboard players set #nitro wl.v 1
scoreboard players set #k wl.v 14
scoreboard players operation #max wl.v *= #k wl.v
scoreboard players set #k wl.v 10
scoreboard players operation #max wl.v /= #k wl.v
scoreboard players set #k wl.v 3
scoreboard players operation #accel wl.v *= #k wl.v
scoreboard players operation #jerk wl.v *= #k wl.v
execute store result storage wl:car y.yaw float .1 run scoreboard players get @s wl.yaw
function wl:car/flames with storage wl:car y
scoreboard players remove @s wl.nit 1
execute if score @s wl.nit matches 0 run scoreboard players set @s wl.nit -300
