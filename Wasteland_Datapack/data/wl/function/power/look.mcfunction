# those from before 0.15 shot without power
execute as @e[type=minecraft:item_display,tag=wl.d_turret,tag=!wl.told,tag=!wl.on] at @s run function wl:power/turret_off
# turrets count too, or nobody could connect the first one
execute store result score #machines wl.v if entity @e[type=minecraft:item_display,tag=wl.dev,tag=!wl.d_spikes,tag=!wl.d_wire,tag=!wl.d_mine,tag=!wl.d_barricade_wood,tag=!wl.d_barricade_steel]
execute store result score #m wl.v if entity @e[type=minecraft:item_display,tag=wl.m]
execute unless score #m wl.v = #was wl.v run scoreboard players set #dirty wl.v 1
scoreboard players operation #was wl.v = #m wl.v
