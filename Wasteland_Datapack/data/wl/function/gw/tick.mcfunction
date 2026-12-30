execute as @e[type=minecraft:marker,tag=wl.gwput] at @s align xyz positioned ~.5 ~.5 ~.5 run function wl:gw/place
execute if score #bench wl.v matches 4 run function wl:gw/second
execute if score #walls wl.v matches 1.. at @a as @e[type=minecraft:interaction,tag=wl.gwi,distance=..7] at @s run function wl:gw/click
execute if score #walls wl.v matches 1.. as @e[type=minecraft:item_display,tag=wl.gwbusy] at @s run function wl:gw/anim
