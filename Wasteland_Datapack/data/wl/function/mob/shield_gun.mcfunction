summon minecraft:marker ~ ~ ~ {Tags:["wl.eye"]}
tp @e[type=minecraft:marker,tag=wl.eye,limit=1] ~ ~ ~ ~ ~
execute store result score #from wl.v run data get entity @e[type=minecraft:marker,tag=wl.eye,limit=1] Rotation[0]
kill @e[type=minecraft:marker,tag=wl.eye]
function wl:mob/shield
