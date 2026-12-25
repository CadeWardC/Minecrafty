scoreboard players set #make wl.v 0
scoreboard players set #use wl.v 0
scoreboard players set #store wl.v 0
scoreboard players set #banks wl.v 0
scoreboard players set #dry wl.v 0
scoreboard players set #box wl.v 0
scoreboard players set #guard wl.v 0
scoreboard players set #light wl.v 0
scoreboard players set #work wl.v 0
execute as @e[type=minecraft:item_display,tag=wl.m] if score @s wl.net = #net wl.v run function wl:power/add
