execute if score #shot wl.v matches 1 run return 0
execute unless data entity @s {DeathTime:0s} run return 0
scoreboard players set #blocked wl.v 0
execute if entity @s[tag=wl.riot] run function wl:mob/shield_gun
execute if score #blocked wl.v matches 1 run return 0
scoreboard players set #left wl.v 34
function wl:dev/los
