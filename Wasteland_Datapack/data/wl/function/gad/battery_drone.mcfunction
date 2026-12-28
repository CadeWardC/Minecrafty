execute if score @s wl.bat matches ..0 run scoreboard players set @s wl.bat 1
scoreboard players set #b wl.v 90
scoreboard players operation #b wl.v -= @s wl.bat
execute store result storage wl:gad b.n int 1 run scoreboard players get #b wl.v
function wl:gad/battery with storage wl:gad b
