execute at @a[tag=wl.who,limit=1] run summon minecraft:item ~ ~ ~ {Tags:["wl.back"],PickupDelay:0,Item:{id:"minecraft:stone",count:1}}
execute unless entity @a[tag=wl.who,limit=1] run summon minecraft:item ^ ^ ^.4 {Tags:["wl.back"],PickupDelay:5,Item:{id:"minecraft:stone",count:1}}
data modify entity @e[type=minecraft:item,tag=wl.back,limit=1] Item set from entity @s item
tag @e[type=minecraft:item,tag=wl.back] remove wl.back
item replace entity @s contents with minecraft:air
