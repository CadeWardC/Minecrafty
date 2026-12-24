particle minecraft:campfire_cosy_smoke ~ ~1.5 ~ .4 .2 .4 .02 3 force
particle minecraft:flame ~ ~1.2 ~ .5 .3 .5 .02 4 force
execute if block ~ ~-.6 ~ #wl:bullet_pass if block ~ ~ ~ #wl:bullet_pass positioned ~ ~-.6 ~ unless entity @s[y=-80,dy=16] run return run tp @s ~ ~ ~ ~22 ~
function wl:hunter/crash
