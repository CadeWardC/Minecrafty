scoreboard players set @s wl.age 20
scoreboard players operation @s wl.hp += #pow wl.v
execute if score @s wl.hp >= @s wl.max run setblock ~ ~ ~ minecraft:air destroy
execute if score @s wl.hp >= @s wl.max run return run kill @s
scoreboard players operation #s wl.v = @s wl.hp
scoreboard players set #10 wl.v 10
scoreboard players operation #s wl.v *= #10 wl.v
scoreboard players operation #s wl.v /= @s wl.max
execute store result storage wl:mob c.n int 1 run scoreboard players get #s wl.v
function wl:mob/crack_look with storage wl:mob c
