tag @s add wl.taken
execute store result score #r wl.v run random value 1..100
execute store result score #k wl.v run random value 0..2
execute if score #r wl.v matches 46.. run function wl:spawn/walker
execute if score #r wl.v matches ..45 if score #k wl.v matches 0 run function wl:spawn/bomber
execute if score #r wl.v matches ..45 if score #k wl.v matches 1 run function wl:spawn/runner
execute if score #r wl.v matches ..45 if score #k wl.v matches 2 run function wl:spawn/screamer
execute as @e[type=#wl:diggers,distance=..1.2,tag=!wl.inside] run function wl:tower/member
tag @e[type=#wl:diggers,distance=..1.2,tag=wl.inside,tag=!wl.placed] add wl.in4
tag @e[type=#wl:diggers,distance=..1.2,tag=wl.inside] add wl.placed
particle minecraft:large_smoke ~ ~1 ~ .3 .6 .3 .02 12
