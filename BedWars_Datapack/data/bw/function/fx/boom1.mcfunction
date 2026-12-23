function bw:fx/src
summon armor_stand ~ ~ ~ {Tags:["bw.boomer","bw.ent"],Marker:1b,Invisible:1b,NoGravity:1b,Invulnerable:1b,equipment:{mainhand:{id:"minecraft:stone",count:1,components:{"minecraft:enchantments":{"bw:boom":1}}}}}
execute as @a[tag=bw.in,scores={bw.state=1},distance=..4] run function bw:fx/boom1_hurt
