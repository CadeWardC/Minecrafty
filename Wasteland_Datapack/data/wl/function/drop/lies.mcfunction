particle minecraft:campfire_signal_smoke ~ ~1 ~ 0 1 0 .07 0 force
particle minecraft:campfire_signal_smoke ~ ~2 ~ .1 .5 .1 .01 3 force
execute if block ~ ~ ~ minecraft:barrel run return 0
function wl:drop/done
