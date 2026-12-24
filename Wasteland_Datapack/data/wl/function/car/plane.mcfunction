execute if score #gnd wl.v matches 1 run function wl:car/taxi
execute if score #gnd wl.v matches 0 run function wl:car/wings
# split the speed into along and up
scoreboard players operation #p wl.v = @s wl.pit
scoreboard players operation #p wl.v %= #3600 wl.v
execute store result storage wl:car a.s int 1 run scoreboard players get #p wl.v
scoreboard players operation #p wl.v += #900 wl.v
scoreboard players operation #p wl.v %= #3600 wl.v
execute store result storage wl:car a.c int 1 run scoreboard players get #p wl.v
function wl:car/sincos with storage wl:car a
scoreboard players operation #cos wl.v *= @s wl.spd
scoreboard players operation #cos wl.v /= #1000 wl.v
scoreboard players operation @s wl.hs = #cos wl.v
execute if score #gnd wl.v matches 1 if score #off wl.v matches 0 run return run scoreboard players set @s wl.vy -80
execute if score #gnd wl.v matches 1 if score @s wl.vy matches ..19 run scoreboard players set @s wl.vy 20
scoreboard players operation #sin wl.v *= @s wl.spd
scoreboard players operation #sin wl.v /= #1000 wl.v
scoreboard players set #to wl.v 0
scoreboard players operation #to wl.v -= #sin wl.v
execute if score @s wl.spd < #stall wl.v run scoreboard players operation #to wl.v += @s wl.spd
execute if score @s wl.spd < #stall wl.v run scoreboard players operation #to wl.v -= #stall wl.v
# the plane follows its nose a little later
scoreboard players operation #d wl.v = #to wl.v
scoreboard players operation #d wl.v -= @s wl.vy
execute if score #d wl.v matches 1..5 run scoreboard players set #d wl.v 6
scoreboard players operation #d wl.v /= #6 wl.v
execute if score #d wl.v matches 70.. run scoreboard players set #d wl.v 70
execute if score #d wl.v matches ..-70 run scoreboard players set #d wl.v -70
scoreboard players operation @s wl.vy += #d wl.v
