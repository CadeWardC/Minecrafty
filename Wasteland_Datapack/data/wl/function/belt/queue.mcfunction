tag @s remove wl.stuck
tag @s remove wl.jam
execute unless block ^ ^ ^.25 #wl:walk_through unless block ^ ^ ^.25 minecraft:petrified_oak_slab run tag @s add wl.jam
execute if entity @s[tag=!wl.jam] positioned ^ ^ ^.35 if entity @e[type=minecraft:item,tag=wl.jam,distance=..0.25] run tag @s add wl.stuck
execute if entity @s[tag=wl.stuck] run tag @s add wl.jam
execute if entity @s[tag=wl.jam] run data modify entity @s Age set value 0s
