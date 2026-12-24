execute if score #shot wl.v matches 1 run return 0
execute unless data entity @s {DeathTime:0s} run return 0
scoreboard players set #left wl.v 50
function wl:dev/los
