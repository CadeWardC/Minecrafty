tag @e[type=item,tag=bw.back] remove bw.back
summon item ~ ~1 ~ {Tags:["bw.back","bw.seen"],Item:{id:"minecraft:stone",count:1},PickupDelay:0s}
$item replace entity @e[type=item,tag=bw.back,limit=1] contents from entity @s container.$(s)
$item replace entity @s container.$(s) with air
execute at @a[tag=bw.view,limit=1] run tp @e[type=item,tag=bw.back,limit=1] ~ ~ ~
