scoreboard players set @s wl.bar 0
execute store result bossbar wl:b0 max run scoreboard players get #hp wl.v
bossbar set wl:b0 visible true
function wl:boss/bar_name_0 with storage wl:boss n
