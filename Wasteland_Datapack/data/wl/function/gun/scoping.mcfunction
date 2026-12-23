execute if score @s wl.rl matches 1.. run return 0
execute unless score @s wl.aimt matches 1.. run function wl:gun/save_slot
scoreboard players add @s wl.aimt 1
