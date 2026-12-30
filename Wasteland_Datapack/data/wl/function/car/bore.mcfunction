scoreboard players add #dug wl.v 1
execute if block ~ ~ ~ #wl:hard run scoreboard players add #hard wl.v 1
$loot spawn $(x) $(y) $(z) mine ~ ~ ~ minecraft:diamond_pickaxe
particle minecraft:campfire_cosy_smoke ~ ~ ~ .3 .3 .3 .01 1
setblock ~ ~ ~ minecraft:air
