tag @s remove wl.full
execute if score @s wl.s0 matches 0 positioned ~-0.5 ~-.5 ~-0.2 run tag @e[type=minecraft:item,dx=0,dy=0,dz=0] add wl.cand
execute if entity @e[type=minecraft:item,tag=wl.cand,distance=..2.5,limit=1] run function wl:sort/enter
execute if score @s wl.s1 matches 0 positioned ~-0.8 ~-.5 ~-0.5 run tag @e[type=minecraft:item,dx=0,dy=0,dz=0] add wl.cand
execute if entity @e[type=minecraft:item,tag=wl.cand,distance=..2.5,limit=1] run function wl:sort/enter
execute if score @s wl.s2 matches 0 positioned ~-0.5 ~-.5 ~-0.8 run tag @e[type=minecraft:item,dx=0,dy=0,dz=0] add wl.cand
execute if entity @e[type=minecraft:item,tag=wl.cand,distance=..2.5,limit=1] run function wl:sort/enter
execute if score @s wl.s3 matches 0 positioned ~-0.2 ~-.5 ~-0.5 run tag @e[type=minecraft:item,dx=0,dy=0,dz=0] add wl.cand
execute if entity @e[type=minecraft:item,tag=wl.cand,distance=..2.5,limit=1] run function wl:sort/enter
execute positioned ~-.5 ~-.2 ~-.5 run tag @e[type=minecraft:item,dx=0,dy=0,dz=0] add wl.cand
execute if entity @e[type=minecraft:item,tag=wl.cand,distance=..2.5,limit=1] run function wl:sort/enter
