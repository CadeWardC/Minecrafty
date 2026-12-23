scoreboard players set #c bw.v 0
execute as @e[type=item,distance=..4] if items entity @s contents diamond run function bw:gen/cnt
execute if score #c bw.v < #cap bw.v run summon item ~ ~0.3 ~ {Tags:["bw.seen"],Item:{id:"minecraft:diamond",count:1},Age:-32768s,PickupDelay:5s,Motion:[0d,0.05d,0d]}
