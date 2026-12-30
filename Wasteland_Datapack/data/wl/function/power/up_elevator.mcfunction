scoreboard players remove #left wl.v 1
execute if score #left wl.v matches 1.. if entity @e[type=minecraft:item_display,tag=wl.d_elevator,distance=..0.4] positioned ~ ~1 ~ run return run function wl:power/up_elevator
execute unless block ~ ~ ~ minecraft:air run return run title @a[tag=wl.who] actionbar {"text": "No room up there", "color": "yellow"}
clear @a[tag=wl.who,gamemode=!creative] minecraft:bat_spawn_egg[minecraft:custom_data~{wl:"elevator"}] 1
execute positioned ~ ~-.4 ~ run summon minecraft:marker ~ ~ ~ {Tags:["wl.put","wl.k_elevator"]}
