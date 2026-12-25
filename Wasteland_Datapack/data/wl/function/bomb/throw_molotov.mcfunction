advancement revoke @s only wl:throw_molotov
execute if score @s wl.th matches 1.. run return 0
scoreboard players set @s wl.th 20
clear @s[gamemode=!creative] minecraft:music_disc_5[minecraft:custom_data~{wl:"molotov"}] 1
execute at @s run playsound minecraft:entity.snowball.throw player @a ~ ~ ~ 1 .7
execute at @s run function wl:bomb/go_molotov
