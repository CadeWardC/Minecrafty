scoreboard players set @s wl.loud 20
execute if entity @s[gamemode=creative] run return 0
execute if entity @s[tag=wl.safe] run return 0
execute store result storage wl:gun n.r int 1 run scoreboard players get #noise wl.v
tag @s add wl.hunted
function wl:gun/heard with storage wl:gun n
tag @s remove wl.hunted
