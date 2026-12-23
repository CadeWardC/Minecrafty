scoreboard players remove @s bw.ea 600
scoreboard players set #c bw.v 0
execute as @e[type=item,distance=..3] if items entity @s contents emerald run function bw:gen/cnt
execute if score #c bw.v matches ..9 run summon item ~ ~0.3 ~ {Tags:["bw.seen"],Item:{id:"minecraft:emerald",count:1},Age:-32768s,PickupDelay:5s,Motion:[0d,0.05d,0d]}
