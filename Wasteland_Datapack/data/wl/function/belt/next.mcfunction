scoreboard players remove #left wl.v 1
execute if score #left wl.v matches 1.. if entity @e[type=minecraft:item_display,tag=wl.d_conveyor,distance=..0.4,limit=1] positioned ^ ^ ^1 run return run function wl:belt/next
execute unless block ~ ~ ~ #minecraft:replaceable run return run title @a[tag=wl.who] actionbar {"text": "Something is in the way", "color": "yellow"}
clear @a[tag=wl.who,gamemode=!creative] minecraft:bat_spawn_egg[minecraft:custom_data~{wl:"conveyor"}] 1
execute positioned ~ ~-.4 ~ run summon minecraft:marker ~ ~ ~ {Tags:["wl.put","wl.k_conveyor"]}
