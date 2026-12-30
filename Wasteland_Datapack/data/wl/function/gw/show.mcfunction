scoreboard players operation @s wl.made = #r wl.v
execute positioned ^1.5 ^-0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_result,distance=..0.3,limit=1] run item replace entity @s contents with minecraft:air
execute positioned ^1.5 ^-0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_result,distance=..0.3,limit=1] run data remove entity @s brightness
execute positioned ^ ^-.08 ^.06 run data modify entity @e[type=minecraft:text_display,tag=wl.gwt,distance=..0.3,limit=1] text set value ""
execute if score #r wl.v matches 84 run function wl:gw/show_84
execute if score #r wl.v matches -86 run function wl:gw/more_84
execute if score #r wl.v matches 85 run function wl:gw/show_85
execute if score #r wl.v matches -87 run function wl:gw/more_85
execute if score #r wl.v matches 86 run function wl:gw/show_86
execute if score #r wl.v matches -88 run function wl:gw/more_86
execute if score #r wl.v matches 87 run function wl:gw/show_87
execute if score #r wl.v matches -89 run function wl:gw/more_87
execute if score #r wl.v matches 88 run function wl:gw/show_88
execute if score #r wl.v matches -90 run function wl:gw/more_88
execute if score #r wl.v matches 89 run function wl:gw/show_89
execute if score #r wl.v matches -91 run function wl:gw/more_89
execute if score #r wl.v matches 90 run function wl:gw/show_90
execute if score #r wl.v matches -92 run function wl:gw/more_90
execute if score #r wl.v matches 91 run function wl:gw/show_91
execute if score #r wl.v matches -93 run function wl:gw/more_91
