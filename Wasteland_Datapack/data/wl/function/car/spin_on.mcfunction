tag @s add wl.on
execute if entity @s[tag=wl.t_heli] as @e[tag=wl.me,tag=wl.body,distance=..12] run data modify entity @s item.components."minecraft:item_model" set value "wl:heli_on"
execute if entity @s[tag=wl.t_chopper] as @e[tag=wl.me,tag=wl.body,distance=..12] run data modify entity @s item.components."minecraft:item_model" set value "wl:chopper_on"
execute if entity @s[tag=wl.t_plane] as @e[tag=wl.me,tag=wl.body,distance=..12] run data modify entity @s item.components."minecraft:item_model" set value "wl:plane_on"
execute if entity @s[tag=wl.t_cargo] as @e[tag=wl.me,tag=wl.body,distance=..12] run data modify entity @s item.components."minecraft:item_model" set value "wl:cargo_on"
