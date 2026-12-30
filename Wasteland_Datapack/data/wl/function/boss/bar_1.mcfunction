scoreboard players set @s wl.bar 1
execute store result bossbar wl:b1 max run scoreboard players get #hp wl.v
bossbar set wl:b1 visible true
function wl:boss/bar_name_1 with storage wl:boss n
