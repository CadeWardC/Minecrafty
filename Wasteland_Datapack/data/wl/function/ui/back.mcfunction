# hands out what is in slot $(c)
data remove storage wl:ui b
$data modify storage wl:ui b set from block ~ ~ ~ Items[{Slot:$(c)b}]
$item replace block ~ ~ ~ container.$(c) with minecraft:air
data remove storage wl:ui b.Slot
# to whoever clicked in a list, if somebody did
execute at @a[tag=wl.click,distance=..10,limit=1] run summon minecraft:item ~ ~ ~ {Tags:["wl.back"],PickupDelay:0,Item:{id:"minecraft:stone",count:1}}
execute unless entity @a[tag=wl.click,distance=..10] at @p[distance=..10] run summon minecraft:item ~ ~ ~ {Tags:["wl.back"],PickupDelay:0,Item:{id:"minecraft:stone",count:1}}
execute unless entity @p[distance=..10] run summon minecraft:item ~ ~1 ~ {Tags:["wl.back"],PickupDelay:0,Item:{id:"minecraft:stone",count:1}}
data modify entity @e[type=item,tag=wl.back,limit=1] Item set from storage wl:ui b
tag @e[type=item,tag=wl.back] remove wl.back
