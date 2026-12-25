execute unless entity @e[type=item_display,tag=wl.d_chem,tag=wl.on,distance=..8] run title @s actionbar {"text": "You need to be next to a chemistry station with power", "color": "red"}
execute unless entity @e[type=item_display,tag=wl.d_chem,tag=wl.on,distance=..8] run return run dialog clear @s
data modify storage wl:ui d.msg set value " "
data modify storage wl:ui d.col set value "gray"
execute if score #use wl.v matches 20 run function wl:bench/tab_chem
execute if score #use wl.v matches 1134 run function wl:bench/craft_134
execute if score #use wl.v matches 1135 run function wl:bench/craft_135
execute if score #use wl.v matches 1136 run function wl:bench/craft_136
execute if score #use wl.v matches 1137 run function wl:bench/craft_137
execute if score #use wl.v matches 1138 run function wl:bench/craft_138
execute if score #use wl.v matches 1139 run function wl:bench/craft_139
execute if score #use wl.v matches 1140 run function wl:bench/craft_140
execute if score #use wl.v matches 1141 run function wl:bench/craft_141
execute if score #use wl.v matches 1142 run function wl:bench/craft_142
execute if score #use wl.v matches 1143 run function wl:bench/craft_143
execute if score #use wl.v matches 1144 run function wl:bench/craft_144
