scoreboard players set #unaware wl.v 0
execute unless entity @s[tag=wl.z] run return 0
execute if score @s wl.chase matches 1.. run return 0
scoreboard players set #unaware wl.v 1
execute on target run scoreboard players set #unaware wl.v 0
