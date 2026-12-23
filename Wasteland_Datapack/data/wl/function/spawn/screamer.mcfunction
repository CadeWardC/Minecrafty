summon minecraft:zombie ~ ~ ~ {Tags:["wl.fresh","wl.typed","wl.z"]}
execute as @e[type=minecraft:zombie,tag=wl.fresh,distance=..2] run function wl:mob/new_typed
execute as @e[type=minecraft:zombie,tag=wl.fresh,distance=..2] at @s run function wl:mob/make/screamer
tag @e[tag=wl.fresh,distance=..2] remove wl.fresh
