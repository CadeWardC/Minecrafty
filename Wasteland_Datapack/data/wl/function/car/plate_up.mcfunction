scoreboard players set #k wl.v 50
scoreboard players operation #full wl.v *= #k wl.v
scoreboard players operation #full wl.v /= #100 wl.v
execute if score @s wl.hp matches ..-1 run scoreboard players set @s wl.hp 0
scoreboard players operation @s wl.hp += #full wl.v
