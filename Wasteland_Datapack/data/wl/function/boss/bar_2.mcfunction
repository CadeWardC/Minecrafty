scoreboard players set @s wl.bar 2
execute store result bossbar wl:b2 max run scoreboard players get #hp wl.v
bossbar set wl:b2 visible true
function wl:boss/bar_name_2 with storage wl:boss n
