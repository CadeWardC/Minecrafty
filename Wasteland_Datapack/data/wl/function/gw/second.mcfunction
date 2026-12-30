execute store result score #walls wl.v if entity @e[type=minecraft:item_display,tag=wl.gwb]
execute if score #walls wl.v matches 1.. as @e[type=minecraft:item_display,tag=wl.gwb] at @s run function wl:gw/check
