execute if score @s wl.spd matches 0 run return run scoreboard players set @s wl.acc 0
scoreboard players operation #a wl.v = @s wl.spd
execute if score #a wl.v matches ..-1 run scoreboard players operation #a wl.v *= #-1 wl.v
scoreboard players operation #a wl.v /= #40 wl.v
scoreboard players add #a wl.v 5
function wl:car/slower
