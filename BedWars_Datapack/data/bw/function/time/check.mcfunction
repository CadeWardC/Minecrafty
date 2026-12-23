execute if score #time bw.v matches 360 run function bw:time/ev0
execute if score #time bw.v matches 720 run function bw:time/ev1
execute if score #time bw.v matches 1080 run function bw:time/ev2
execute if score #time bw.v matches 1440 run function bw:time/ev3
execute if score #time bw.v matches 1800 run function bw:time/ev4
execute if score #time bw.v matches 2400 run function bw:time/ev5
execute if score #time bw.v matches 3000 run function bw:time/ev6
execute if score #time bw.v matches 0..359 run scoreboard players set #left bw.v 360
execute if score #time bw.v matches 0..359 run data modify storage bw:side ev set value "Diamond II"
execute if score #time bw.v matches 360..719 run scoreboard players set #left bw.v 720
execute if score #time bw.v matches 360..719 run data modify storage bw:side ev set value "Emerald II"
execute if score #time bw.v matches 720..1079 run scoreboard players set #left bw.v 1080
execute if score #time bw.v matches 720..1079 run data modify storage bw:side ev set value "Diamond III"
execute if score #time bw.v matches 1080..1439 run scoreboard players set #left bw.v 1440
execute if score #time bw.v matches 1080..1439 run data modify storage bw:side ev set value "Emerald III"
execute if score #time bw.v matches 1440..1799 run scoreboard players set #left bw.v 1800
execute if score #time bw.v matches 1440..1799 run data modify storage bw:side ev set value "Beds gone"
execute if score #time bw.v matches 1800..2399 run scoreboard players set #left bw.v 2400
execute if score #time bw.v matches 1800..2399 run data modify storage bw:side ev set value "Sudden Death"
execute if score #time bw.v matches 2400..2999 run scoreboard players set #left bw.v 3000
execute if score #time bw.v matches 2400..2999 run data modify storage bw:side ev set value "Game End"
scoreboard players operation #left bw.v -= #time bw.v
scoreboard players operation #m bw.v = #left bw.v
scoreboard players operation #m bw.v /= #60 bw.v
scoreboard players operation #s bw.v = #left bw.v
scoreboard players operation #s bw.v %= #60 bw.v
execute store result storage bw:side m int 1 run scoreboard players get #m bw.v
execute store result storage bw:side s int 1 run scoreboard players get #s bw.v
data modify storage bw:side z set value ""
execute if score #s bw.v matches ..9 run data modify storage bw:side z set value "0"
