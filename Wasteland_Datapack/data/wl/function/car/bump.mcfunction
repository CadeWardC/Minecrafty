execute unless score @s wl.hs matches 60.. unless score @s wl.hs matches ..-60 run return 0
execute store result score #x wl.v run data get entity @s Pos[0] 1000
execute store result score #z wl.v run data get entity @s Pos[2] 1000
scoreboard players operation #x wl.v -= @s wl.px
scoreboard players operation #z wl.v -= @s wl.pz
scoreboard players operation #x wl.v *= #x wl.v
scoreboard players operation #z wl.v *= #z wl.v
scoreboard players operation #x wl.v += #z wl.v
# not moved at all: it waits for land that is still loading. (Walls are seen by car/nose before it touches them)
execute if score #x wl.v matches 0 if entity @s[tag=wl.air] run return 0
scoreboard players operation #z wl.v = @s wl.hs
scoreboard players operation #z wl.v *= #z wl.v
scoreboard players operation #z wl.v /= #5 wl.v
execute if score #x wl.v < #z wl.v run return run function wl:car/crash
scoreboard players operation #z wl.v *= #3 wl.v
execute if score #x wl.v < #z wl.v run function wl:car/scrape
