execute if score @s wl.zap > #now wl.v run return 0
execute positioned ~ ~.9 ~ unless entity @e[type=minecraft:item_display,tag=wl.d_fence,tag=wl.on,distance=..1.35] run return 0
function wl:power/shock
