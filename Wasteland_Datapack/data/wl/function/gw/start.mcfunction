tag @s add wl.gwbusy
scoreboard players set @s wl.gt 0
scoreboard players add #gid wl.v 1
scoreboard players operation @s wl.gid = #gid wl.v
scoreboard players operation @a[tag=wl.who,limit=1] wl.gid = #gid wl.v
execute positioned ^ ^-.08 ^.06 run data modify entity @e[type=minecraft:text_display,tag=wl.gwt,distance=..0.3,limit=1] text set value ""
