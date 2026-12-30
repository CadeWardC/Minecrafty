execute unless entity @e[type=item_display,tag=wl.d_chem,tag=wl.on,distance=..8] run title @s actionbar {"text": "You need to be next to a chemistry station with power", "color": "red"}
execute unless entity @e[type=item_display,tag=wl.d_chem,tag=wl.on,distance=..8] run return run dialog clear @s
data modify storage wl:ui d.msg set value " "
data modify storage wl:ui d.col set value "gray"
execute if score #use wl.v matches 20 run function wl:bench/tab_chem
execute if score #use wl.v matches 1138 run function wl:bench/craft_138
execute if score #use wl.v matches 1139 run function wl:bench/craft_139
execute if score #use wl.v matches 1140 run function wl:bench/craft_140
execute if score #use wl.v matches 1141 run function wl:bench/craft_141
execute if score #use wl.v matches 1142 run function wl:bench/craft_142
execute if score #use wl.v matches 1143 run function wl:bench/craft_143
execute if score #use wl.v matches 1144 run function wl:bench/craft_144
execute if score #use wl.v matches 1145 run function wl:bench/craft_145
execute if score #use wl.v matches 1146 run function wl:bench/craft_146
execute if score #use wl.v matches 1147 run function wl:bench/craft_147
execute if score #use wl.v matches 1148 run function wl:bench/craft_148
