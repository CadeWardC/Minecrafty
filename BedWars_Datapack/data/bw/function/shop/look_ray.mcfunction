# Both 1-block boxes touch the villager's hitbox only when this point is inside it
execute if entity @e[type=interaction,tag=bw.npc,tag=bw.ent,dx=0] positioned ~-1 ~-1 ~-1 if entity @e[type=interaction,tag=bw.npc,tag=bw.ent,dx=0] positioned ~1 ~1 ~1 run return run function bw:shop/look_hit
scoreboard players remove #ray bw.v 1
execute if score #ray bw.v matches 1.. positioned ^ ^ ^0.25 run function bw:shop/look_ray
