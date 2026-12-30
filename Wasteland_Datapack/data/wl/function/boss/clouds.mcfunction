summon minecraft:marker ~ ~ ~ {Tags:["wl.bolt"]}
execute store result score #x wl.v run random value -50..50
execute store result score #z wl.v run random value -50..50
execute store result storage wl:boss c.x double .1 run scoreboard players get #x wl.v
execute store result storage wl:boss c.z double .1 run scoreboard players get #z wl.v
function wl:boss/cloud with storage wl:boss c
execute store result score #x wl.v run random value -50..50
execute store result score #z wl.v run random value -50..50
execute store result storage wl:boss c.x double .1 run scoreboard players get #x wl.v
execute store result storage wl:boss c.z double .1 run scoreboard players get #z wl.v
function wl:boss/cloud with storage wl:boss c
execute store result score #x wl.v run random value -50..50
execute store result score #z wl.v run random value -50..50
execute store result storage wl:boss c.x double .1 run scoreboard players get #x wl.v
execute store result storage wl:boss c.z double .1 run scoreboard players get #z wl.v
function wl:boss/cloud with storage wl:boss c
