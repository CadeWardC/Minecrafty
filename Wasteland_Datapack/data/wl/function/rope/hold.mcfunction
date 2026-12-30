scoreboard players remove @s wl.held 1
execute if score @s wl.held matches 1.. run return 0
tag @s remove wl.roped
execute if entity @s[tag=wl.roping] run function wl:rope/idle
