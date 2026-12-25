tag @s remove wl.open
setblock ~ ~ ~ minecraft:barrier
execute positioned ~ ~-.51 ~ run data modify entity @e[type=minecraft:interaction,tag=wl.tap,distance=..0.3,limit=1] height set value 1.02f
function wl:dev/look_gate
execute unless entity @e[type=minecraft:item_display,tag=wl.d_gate,distance=.5..1.1,tag=!wl.open] run playsound minecraft:block.iron_door.close block @a ~ ~ ~ 1 0.8
