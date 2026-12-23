tag @s remove bw.fist
scoreboard players set #ray bw.v 36
execute anchored eyes positioned ^ ^ ^ run function bw:fist/ray
execute if entity @s[tag=bw.fist,gamemode=adventure] run gamemode survival @s
execute if entity @s[tag=!bw.fist,gamemode=survival] run gamemode adventure @s
