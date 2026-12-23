execute if score @s wl.gunplay matches 50.. run return 0
execute if score #xp wl.v matches ..0 run return 0
execute unless score @s wl.skill matches 1 run scoreboard players set @s wl.got 0
scoreboard players set @s wl.skill 1
scoreboard players operation @s wl.got += #xp wl.v
scoreboard players set @s wl.show 50
scoreboard players operation @s wl.gunplay_xp += #xp wl.v
function wl:skill/check_gunplay
