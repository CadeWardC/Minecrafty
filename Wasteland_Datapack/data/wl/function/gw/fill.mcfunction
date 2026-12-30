execute if score #use wl.v matches 1084 run function wl:gw/fill_84
execute if score #use wl.v matches 1085 run function wl:gw/fill_85
execute if score #use wl.v matches 1086 run function wl:gw/fill_86
execute if score #use wl.v matches 1087 run function wl:gw/fill_87
execute if score #use wl.v matches 1088 run function wl:gw/fill_88
execute if score #use wl.v matches 1089 run function wl:gw/fill_89
execute if score #use wl.v matches 1090 run function wl:gw/fill_90
execute if score #use wl.v matches 1091 run function wl:gw/fill_91
scoreboard players set @s wl.made -99
function wl:gw/look
playsound minecraft:entity.item_frame.add_item block @a ~ ~ ~ .8 1
