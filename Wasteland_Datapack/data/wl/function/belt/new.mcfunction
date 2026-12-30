tag @s add wl.belt
scoreboard players operation @s wl.face = #rot wl.v
execute if entity @s[tag=wl.d_conveyor] if score #aim wl.v matches 1.. run function wl:belt/aimed
scoreboard players set #aim wl.v 0
execute if entity @s[tag=wl.d_elevator] positioned ~ ~-1 ~ if entity @e[type=minecraft:item_display,tag=wl.d_elevator,distance=..0.1,limit=1] run function wl:belt/same
