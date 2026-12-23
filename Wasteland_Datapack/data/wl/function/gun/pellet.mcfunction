# two dice each way, so most bullets land near the middle
execute store result score #ry wl.v run random value -50..50
execute store result score #d wl.v run random value -50..50
scoreboard players operation #ry wl.v += #d wl.v
scoreboard players operation #ry wl.v *= #hip wl.v
execute store result storage wl:gun r.y double 0.0001 run scoreboard players get #ry wl.v
execute store result score #ry wl.v run random value -50..50
execute store result score #d wl.v run random value -50..50
scoreboard players operation #ry wl.v += #d wl.v
scoreboard players operation #ry wl.v *= #hip wl.v
execute store result storage wl:gun r.p double 0.0001 run scoreboard players get #ry wl.v
scoreboard players operation #left wl.v = #steps wl.v
scoreboard players operation #bodies wl.v = #pierce wl.v
function wl:gun/ray with storage wl:gun r
tag @e[tag=wl.hit] remove wl.hit
scoreboard players remove #pellets wl.v 1
execute if score #pellets wl.v matches 1.. run function wl:gun/pellet
