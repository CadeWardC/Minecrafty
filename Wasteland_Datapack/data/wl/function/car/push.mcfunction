execute store result score @s wl.px run data get entity @s Pos[0] 1000
execute store result score @s wl.pz run data get entity @s Pos[2] 1000
execute if score @s wl.spd matches 0 unless entity @s[tag=wl.went] run return 0
tag @s remove wl.went
scoreboard players operation @s wl.hs = @s wl.spd
function wl:car/aim
data modify storage wl:car m[1] set from entity @s Motion[1]
data modify entity @s Motion set from storage wl:car m
execute if score @s wl.spd matches 0 run return 0
tag @s add wl.went
scoreboard players operation #a wl.v = @s wl.spd
execute if score #a wl.v matches ..-1 run scoreboard players operation #a wl.v *= #-1 wl.v
scoreboard players operation #b wl.v = #a wl.v
function wl:car/burn
