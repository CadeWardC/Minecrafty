scoreboard players add @s wl.bites 1
execute if score @s wl.bites matches ..7 run return 0
playsound minecraft:entity.item.break block @a ~ ~ ~ 1 .8
particle minecraft:electric_spark ~ ~.6 ~ .3 .3 .3 .1 20
function wl:power/cut
