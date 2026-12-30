# a Gunsmithing Bench from before there were walls for it. What is in it falls out, and the wall with it
setblock ~ ~.5 ~ minecraft:air destroy
execute as @a[distance=..8] run title @s actionbar {"text": "The Gunsmithing Bench goes on a wall now: 4 blocks wide and 2 high", "color": "yellow"}
function wl:bench/broken
