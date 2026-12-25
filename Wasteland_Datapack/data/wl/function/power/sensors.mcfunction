scoreboard players set #flip wl.v 0
# first look with all of them, then switch: a row of tripwire goes on and off as one
scoreboard players remove @e[type=minecraft:item_display,tag=wl.d_tripwire,scores={wl.hold=1..}] wl.hold 1
scoreboard players remove @e[type=minecraft:item_display,tag=wl.d_motion,scores={wl.hold=1..}] wl.hold 1
execute as @e[type=minecraft:item_display,tag=wl.d_tripwire] at @s run function wl:power/sense
execute as @e[type=minecraft:item_display,tag=wl.d_motion] at @s run function wl:power/sense
execute as @e[type=minecraft:item_display,tag=wl.d_tripwire] at @s run function wl:power/settle
execute as @e[type=minecraft:item_display,tag=wl.d_motion] at @s run function wl:power/settle
execute if score #flip wl.v matches 1 run function wl:power/again
