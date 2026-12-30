execute if entity @s[tag=wl.gwbusy] run return run title @a[tag=wl.who] actionbar {"text": "Something is being built here", "color": "yellow"}
scoreboard players set #put wl.v 0
execute positioned ^-0.5 ^-0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_magazine,distance=..0.3,limit=1] at @s run function wl:gw/use_magazine
function wl:gw/look
execute if score #put wl.v matches 1 if score @s wl.made matches 0.. run function wl:gw/auto
