execute store result storage wl:car a.s int 1 run scoreboard players get @s wl.yaw
scoreboard players operation #cos wl.v = @s wl.yaw
scoreboard players operation #cos wl.v += #900 wl.v
scoreboard players operation #cos wl.v %= #3600 wl.v
execute store result storage wl:car a.c int 1 run scoreboard players get #cos wl.v
function wl:car/sincos with storage wl:car a
scoreboard players operation #sin wl.v *= @s wl.hs
scoreboard players operation #cos wl.v *= @s wl.hs
data modify storage wl:car m set value [0d,0d,0d]
execute store result storage wl:car m[0] double -.000001 run scoreboard players get #sin wl.v
execute store result storage wl:car m[2] double .000001 run scoreboard players get #cos wl.v
