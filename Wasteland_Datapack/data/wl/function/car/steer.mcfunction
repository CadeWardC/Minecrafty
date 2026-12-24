scoreboard players operation #a wl.v = @s wl.spd
execute if score #a wl.v matches ..-1 run scoreboard players operation #a wl.v *= #-1 wl.v
execute if score #a wl.v matches 601.. run scoreboard players operation #rate wl.v *= #600 wl.v
execute if score #a wl.v matches 601.. run scoreboard players operation #rate wl.v /= #a wl.v
scoreboard players operation #a wl.v /= #6 wl.v
scoreboard players operation #rate wl.v < #a wl.v
scoreboard players set #to wl.v 0
execute if score #turn wl.v matches 0 unless score #gas wl.v matches 0 run function wl:car/look
function wl:car/wheel
