summon minecraft:zombie ~ ~ ~ {Tags:["wl.fresh","wl.typed","wl.z","wl.boss","wl.hard","wl.b_overlord"],PersistenceRequired:1b}
execute as @e[type=minecraft:zombie,tag=wl.fresh,distance=..2] run function wl:mob/new_typed
execute as @e[type=minecraft:zombie,tag=wl.fresh,distance=..2] at @s run function wl:boss/make_overlord
tag @e[tag=wl.fresh,distance=..2] remove wl.fresh
