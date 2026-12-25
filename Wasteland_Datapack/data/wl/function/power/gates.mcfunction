execute unless entity @e[type=minecraft:item_display,tag=wl.d_gate,limit=1] run return 0
tag @e[type=minecraft:item_display,tag=wl.d_gate] remove wl.want
tag @e[type=minecraft:item_display,tag=wl.d_gate,tag=wl.on] remove wl.hand
execute as @e[type=minecraft:item_display,tag=wl.d_gate,tag=wl.hand,tag=!wl.want] at @s run function wl:power/want
execute as @e[type=minecraft:item_display,tag=wl.d_gate,tag=wl.on,tag=!wl.want] at @s if entity @a[distance=..5,gamemode=!spectator] run function wl:power/want
execute as @e[type=minecraft:item_display,tag=wl.d_gate,tag=wl.on,tag=!wl.want] at @s if entity @a[distance=..14,tag=wl.ride] run function wl:power/want
# never on a car
execute as @e[type=minecraft:item_display,tag=wl.d_gate,tag=wl.open,tag=!wl.want] at @s positioned ~ ~-.5 ~ if entity @e[type=minecraft:pig,tag=wl.car,distance=..2.5] positioned ~ ~.5 ~ run function wl:power/want
execute as @e[type=minecraft:item_display,tag=wl.d_gate,tag=wl.want,tag=!wl.open] at @s run function wl:power/open
execute as @e[type=minecraft:item_display,tag=wl.d_gate,tag=wl.open,tag=!wl.want] at @s run function wl:power/shut
