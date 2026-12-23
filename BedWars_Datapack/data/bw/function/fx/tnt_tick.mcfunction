scoreboard players remove @s bw.fuse 1
execute if score @s bw.fuse matches 1.. run return 0
scoreboard players operation #oid bw.v = @s bw.id
execute positioned ~ ~0.5 ~ run function bw:fx/boom2
kill @s
