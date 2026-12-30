tag @e[type=minecraft:item,tag=wl.cand,distance=..2.5,sort=nearest,limit=1] add wl.moved
tag @e[type=minecraft:item,tag=wl.cand] remove wl.cand
execute as @e[type=minecraft:item,tag=wl.moved,limit=1] run function wl:sort/key
scoreboard players set #ok wl.v 0
function wl:sort/route
tag @e[type=minecraft:item_display,tag=wl.via] remove wl.via
execute if score #ok wl.v matches 0 run tag @s add wl.full
execute if score #ok wl.v matches 0 as @e[type=minecraft:item,tag=wl.moved,limit=1] run data modify entity @s Age set value 0s
tag @e[type=minecraft:item,tag=wl.moved] remove wl.moved
