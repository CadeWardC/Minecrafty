execute if entity @s[tag=wl.sum] run return 0
scoreboard players operation #net wl.v = @s wl.net
function wl:power/count
scoreboard players set #live wl.v 0
execute if score #make wl.v >= #use wl.v run scoreboard players set #live wl.v 1
execute if score #banks wl.v matches 1.. run function wl:power/banks
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.sum] if score @s wl.net = #net wl.v run function wl:power/set
