data modify storage wl:sort src set from block ~ ~ ~ Items[0]
data modify storage wl:sort slot.n set from storage wl:sort src.Slot
data remove storage wl:sort src.Slot
execute at @s run summon minecraft:item ~ ~ ~ {Tags:["wl.moved"],PickupDelay:10,Item:{id:"minecraft:stone",count:1}}
data modify entity @e[type=minecraft:item,tag=wl.moved,limit=1] Item set from storage wl:sort src
execute as @e[type=minecraft:item,tag=wl.moved,limit=1] run function wl:sort/key
execute at @s run function wl:sort/give
tag @e[type=minecraft:item_display,tag=wl.via] remove wl.via
# still here: nothing took it, or only a part. That much stays in the chest
execute if score #ok wl.v matches 1 run function wl:sort/empty with storage wl:sort slot
execute if score #ok wl.v matches 0 run tag @s add wl.full
execute if score #ok wl.v matches 0 store result block ~ ~ ~ Items[0].count int 1 run data get entity @e[type=minecraft:item,tag=wl.moved,limit=1] Item.count
execute if score #ok wl.v matches 0 run kill @e[type=minecraft:item,tag=wl.moved,limit=1]
tag @e[type=minecraft:item,tag=wl.moved] remove wl.moved
