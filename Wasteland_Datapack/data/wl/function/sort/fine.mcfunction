scoreboard players set #in wl.v 0
execute align xyz positioned ~.5 ~.5 ~.5 if entity @e[type=minecraft:item_display,tag=wl.me,distance=..0.1] run scoreboard players set #in wl.v 1
execute if score #in wl.v matches 1 run return run function wl:sort/point
scoreboard players remove #left wl.v 1
execute if score #left wl.v matches 1.. positioned ^ ^ ^.004 run function wl:sort/fine
