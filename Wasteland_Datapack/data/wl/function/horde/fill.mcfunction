execute if score #n wl.v matches ..0 run return run function wl:horde/spread
scoreboard players remove #n wl.v 1
summon minecraft:zombie ~ ~ ~ {Tags:["wl.fresh","wl.horde"],IsBaby:0b}
function wl:horde/fill
