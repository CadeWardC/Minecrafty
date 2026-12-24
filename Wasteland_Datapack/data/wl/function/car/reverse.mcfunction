execute if score @s wl.spd matches 1.. run return run function wl:car/brake
scoreboard players set #to wl.v -260
scoreboard players operation #v wl.v = @s wl.spd
scoreboard players operation #r wl.v = @s wl.acc
scoreboard players operation #by wl.v = #accel wl.v
scoreboard players operation #j wl.v = #jerk wl.v
scoreboard players set #k wl.v 12
function wl:car/ease
scoreboard players operation @s wl.spd = #v wl.v
scoreboard players operation @s wl.acc = #r wl.v
