scoreboard players set @s wl.bar 3
execute store result bossbar wl:b3 max run scoreboard players get #hp wl.v
bossbar set wl:b3 visible true
function wl:boss/bar_name_3 with storage wl:boss n
