scoreboard players set #k wl.v 8
scoreboard players operation #c wl.v = @s wl.many
execute store result storage wl:pw c.m int 1 run scoreboard players operation #c wl.v /= #k wl.v
execute store result storage wl:pw c.n int 1 run scoreboard players get @s wl.many
function wl:power/spilt_7 with storage wl:pw c
