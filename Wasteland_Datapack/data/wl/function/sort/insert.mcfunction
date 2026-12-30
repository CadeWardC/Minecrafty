data modify storage wl:sort it set value {components:{}}
data modify storage wl:sort it merge from entity @e[type=minecraft:item,tag=wl.moved,limit=1] Item
execute store result score #many wl.v run data get storage wl:sort it.count
scoreboard players operation #had wl.v = #many wl.v
function wl:sort/fill
execute if score #many wl.v matches 1.. run function wl:sort/fill_other
execute if score #many wl.v matches 0 run scoreboard players set #ok wl.v 1
execute if score #many wl.v matches 0 run return run kill @e[type=minecraft:item,tag=wl.moved,limit=1]
execute unless score #many wl.v = #had wl.v store result entity @e[type=minecraft:item,tag=wl.moved,limit=1] Item.count int 1 run scoreboard players get #many wl.v
