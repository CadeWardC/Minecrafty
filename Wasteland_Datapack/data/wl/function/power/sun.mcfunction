scoreboard players set #sun wl.v 0
execute if score #time wl.v matches ..11999 if predicate wl:overworld positioned over world_surface if entity @s[distance=..1.2] run scoreboard players set #sun wl.v 1
execute if score #sun wl.v matches 1 run return run function wl:power/on
function wl:power/off
