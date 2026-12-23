scoreboard players remove @s bw.ia 2000
scoreboard players set #c bw.v 0
execute as @e[type=item,distance=..3] if items entity @s contents iron_ingot run function bw:gen/cnt
execute if score #c bw.v < @s bw.capi run summon item ~ ~0.3 ~ {Tags:["bw.seen"],Item:{id:"minecraft:iron_ingot",count:1},Age:-32768s,PickupDelay:5s,Motion:[0d,0.05d,0d]}
