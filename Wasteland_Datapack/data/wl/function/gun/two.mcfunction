summon minecraft:item ~ ~.5 ~ {Tags:["wl.two"],PickupDelay:0,Item:{id:"minecraft:stone",count:1}}
item replace entity @e[type=minecraft:item,tag=wl.two,distance=..2,limit=1] contents from entity @s weapon.offhand
item replace entity @s weapon.offhand with minecraft:air
tag @e[type=minecraft:item,tag=wl.two,distance=..2] remove wl.two
