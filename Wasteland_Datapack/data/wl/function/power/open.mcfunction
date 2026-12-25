tag @s add wl.open
setblock ~ ~ ~ minecraft:light[level=0]
execute positioned ~ ~-.51 ~ run data modify entity @e[type=minecraft:interaction,tag=wl.tap,distance=..0.3,limit=1] height set value 0.3f
function wl:dev/look_gate
execute unless entity @e[type=minecraft:item_display,tag=wl.d_gate,distance=.5..1.1,tag=wl.open] run playsound minecraft:block.iron_door.open block @a ~ ~ ~ 1 0.8
