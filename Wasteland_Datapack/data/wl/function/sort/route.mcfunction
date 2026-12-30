tag @s add wl.via
function wl:sort/find with storage wl:sort
execute if score #was wl.v matches -1 if score @s wl.s0 matches 2 run scoreboard players set #was wl.v 0
execute if score #was wl.v matches -1 if score @s wl.s1 matches 2 run scoreboard players set #was wl.v 1
execute if score #was wl.v matches -1 if score @s wl.s2 matches 2 run scoreboard players set #was wl.v 2
execute if score #was wl.v matches -1 if score @s wl.s3 matches 2 run scoreboard players set #was wl.v 3
execute if score #was wl.v matches 0 positioned ~0 ~ ~1 run return run function wl:sort/to_0
execute if score #was wl.v matches 1 positioned ~-1 ~ ~0 run return run function wl:sort/to_1
execute if score #was wl.v matches 2 positioned ~0 ~ ~-1 run return run function wl:sort/to_2
execute if score #was wl.v matches 3 positioned ~1 ~ ~0 run return run function wl:sort/to_3
