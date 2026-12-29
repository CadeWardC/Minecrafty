execute at @e[type=minecraft:item_display,tag=wl.crashed,distance=..12] run particle minecraft:flame ~ ~1 ~ 1.4 .5 1.4 .01 6 force
execute at @e[type=minecraft:item_display,tag=wl.crashed,distance=..12] run particle minecraft:campfire_cosy_smoke ~ ~1.5 ~ .8 .3 .8 .02 3 force
particle minecraft:campfire_signal_smoke ~ ~1 ~ 0 1 0 .07 0 force
particle minecraft:campfire_signal_smoke ~ ~2 ~ .1 .5 .1 .01 3 force
execute if block ~ ~ ~ minecraft:barrel run return 0
function wl:drop/done
