execute store result score @s wl.px run data get entity @s Pos[0] 1000
execute store result score @s wl.pz run data get entity @s Pos[2] 1000
tag @s remove wl.went
function wl:car/aim
execute store result storage wl:car m[1] double .001 run scoreboard players get @s wl.vy
data modify entity @s Motion set from storage wl:car m
execute unless score @s wl.hs matches 0 run tag @s add wl.went
# in the air the engine burns fuel even when it hangs still
scoreboard players operation #a wl.v = @s wl.spd
execute if score #a wl.v matches ..-1 run scoreboard players operation #a wl.v *= #-1 wl.v
scoreboard players operation #b wl.v = #a wl.v
execute if score #gnd wl.v matches 0 if score #b wl.v matches ..300 run scoreboard players set #b wl.v 300
execute if entity @s[tag=wl.plane] if score #gas wl.v matches 0 run scoreboard players set #b wl.v 0
execute if score #ok wl.v matches 1 if score #gnd wl.v matches 0 run scoreboard players set #gas wl.v 1
execute if score #ok wl.v matches 0 run scoreboard players set #gas wl.v 0
function wl:car/burn
