kill @e[type=minecraft:marker,tag=wl.fresh,tag=wl.bite]
execute as @e[type=minecraft:item_display,tag=wl.fresh] run data modify entity @s item.components."minecraft:item_model" set value "wl:zip_rope"
tag @e[type=minecraft:marker,tag=wl.fresh] add wl.ze
tag @e[tag=wl.fresh] add wl.zip
tag @e[tag=wl.fresh] remove wl.cab
tag @e[type=minecraft:marker,tag=wl.fresh] remove wl.end
tag @e[type=minecraft:marker,tag=wl.fresh] remove wl.main
