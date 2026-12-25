scoreboard players set #state bw.v 3
scoreboard players set #time bw.v 0
scoreboard players set #ev bw.v 0
scoreboard players set #dtier bw.v 0
scoreboard players set #etier bw.v 0
scoreboard players set #dt bw.v 30
scoreboard players set #et bw.v 70
function bw:rules/set
execute in bw:arena store result score #nr bw.v run gamerule natural_health_regeneration
execute if score #nr bw.v matches 1 run tellraw @a[tag=bw.host] {text:"Warning: natural healing is still on in the arena, so players will heal very fast.",color:"red"}
time set noon
weather clear
difficulty normal
execute in bw:arena run difficulty normal
scoreboard players set @e[type=marker,tag=bw.base] bw.bed 1
scoreboard players set @e[type=marker,tag=bw.base] bw.sharp 0
scoreboard players set @e[type=marker,tag=bw.base] bw.prot 0
scoreboard players set @e[type=marker,tag=bw.base] bw.haste 0
scoreboard players set @e[type=marker,tag=bw.base] bw.forge 0
scoreboard players set @e[type=marker,tag=bw.base] bw.pool 0
scoreboard players set @e[type=marker,tag=bw.base] bw.dragon 0
scoreboard players set @e[type=marker,tag=bw.base] bw.tr1 0
scoreboard players set @e[type=marker,tag=bw.base] bw.tr2 0
scoreboard players set @e[type=marker,tag=bw.base] bw.tr3 0
scoreboard players set @e[type=marker,tag=bw.base] bw.trcd 0
scoreboard players set @e[type=marker,tag=bw.base] bw.alive 0
scoreboard players set @e[type=marker,tag=bw.base] bw.dead 0
scoreboard players set @e[type=marker,tag=bw.gen] bw.ia 0
scoreboard players set @e[type=marker,tag=bw.gen] bw.ga 0
scoreboard players set @e[type=marker,tag=bw.gen] bw.ea 0
scoreboard players set @e[type=marker,tag=bw.gen] bw.rate 100
scoreboard players set @e[type=marker,tag=bw.gen] bw.erate 0
scoreboard players set @e[type=marker,tag=bw.gen] bw.capi 32
scoreboard players set @e[type=marker,tag=bw.gen] bw.capg 8
scoreboard players set @a[tag=bw.in] bw.team 0
scoreboard players set @a[tag=bw.in] bw.kills 0
scoreboard players set @a[tag=bw.in] bw.finals 0
scoreboard players set @a[tag=bw.in] bw.bedsb 0
scoreboard players set @a[tag=bw.in] bw.armor 0
scoreboard players set @a[tag=bw.in] bw.pick 0
scoreboard players set @a[tag=bw.in] bw.axe 0
scoreboard players set @a[tag=bw.in] bw.shears 0
scoreboard players set @a[tag=bw.in] bw.milk 0
scoreboard players set @a[tag=bw.in] bw.lht 0
scoreboard players set @a[tag=bw.in] bw.deaths 0
scoreboard players set @a[tag=bw.in] bw.m1 0
scoreboard players set @a[tag=bw.in] bw.m2 0
scoreboard players set @a[tag=bw.in] bw.m3 0
scoreboard players set @a[tag=bw.in] bw.m4 0
scoreboard players set @a[tag=bw.in] bw.m5 0
scoreboard players set @a[tag=bw.in] bw.m6 0
scoreboard players set @a[tag=bw.in] bw.m7 0
scoreboard players set @a[tag=bw.in] bw.m8 0
scoreboard players set @a[tag=bw.in] bw.m9 0
scoreboard players set @a[tag=bw.in] bw.m10 0
scoreboard players set @a[tag=bw.in] bw.m11 0
scoreboard players set @a[tag=bw.in] bw.m12 0
scoreboard players set @a[tag=bw.in] bw.m13 0
scoreboard players set @a[tag=bw.in] bw.m14 0
scoreboard players set @a[tag=bw.in] bw.m15 0
scoreboard players set @a[tag=bw.in] bw.m16 0
scoreboard players operation @a[tag=bw.in] bw.gid = #gid bw.v
scoreboard players set #c1 bw.v 0
scoreboard players set #c2 bw.v 0
scoreboard players set #c3 bw.v 0
scoreboard players set #c4 bw.v 0
scoreboard players set #c5 bw.v 0
scoreboard players set #c6 bw.v 0
scoreboard players set #c7 bw.v 0
scoreboard players set #c8 bw.v 0
scoreboard players set #c9 bw.v 0
scoreboard players set #c10 bw.v 0
scoreboard players set #c11 bw.v 0
scoreboard players set #c12 bw.v 0
scoreboard players set #c13 bw.v 0
scoreboard players set #c14 bw.v 0
scoreboard players set #c15 bw.v 0
scoreboard players set #c16 bw.v 0
# somebody may have joined or left since START
execute store result score #here bw.v if entity @a[tag=bw.in]
scoreboard players set #solo bw.v 0
execute if score #here bw.v matches ..1 run scoreboard players set #solo bw.v 1
execute if score #ts bw.v matches 2.. as @a[tag=bw.in,scores={bw.pref=1..},sort=random] run function bw:start/want
execute as @a[tag=bw.in,scores={bw.team=0},sort=random] run function bw:start/assign
# everybody on one team would be over at once: somebody goes to another one
scoreboard players set #full bw.v 0
execute if score #c1 bw.v matches 1.. run scoreboard players add #full bw.v 1
execute if score #c2 bw.v matches 1.. run scoreboard players add #full bw.v 1
execute if score #c3 bw.v matches 1.. run scoreboard players add #full bw.v 1
execute if score #c4 bw.v matches 1.. run scoreboard players add #full bw.v 1
execute if score #c5 bw.v matches 1.. run scoreboard players add #full bw.v 1
execute if score #c6 bw.v matches 1.. run scoreboard players add #full bw.v 1
execute if score #c7 bw.v matches 1.. run scoreboard players add #full bw.v 1
execute if score #c8 bw.v matches 1.. run scoreboard players add #full bw.v 1
execute if score #c9 bw.v matches 1.. run scoreboard players add #full bw.v 1
execute if score #c10 bw.v matches 1.. run scoreboard players add #full bw.v 1
execute if score #c11 bw.v matches 1.. run scoreboard players add #full bw.v 1
execute if score #c12 bw.v matches 1.. run scoreboard players add #full bw.v 1
execute if score #c13 bw.v matches 1.. run scoreboard players add #full bw.v 1
execute if score #c14 bw.v matches 1.. run scoreboard players add #full bw.v 1
execute if score #c15 bw.v matches 1.. run scoreboard players add #full bw.v 1
execute if score #c16 bw.v matches 1.. run scoreboard players add #full bw.v 1
execute if score #here bw.v matches 2.. if score #full bw.v matches 1 as @a[tag=bw.in,limit=1,sort=random] run function bw:start/assign
execute as @a[tag=bw.in] run function bw:gear/ender
execute as @a[tag=bw.in] in bw:arena run spawnpoint @s 0 95 0
execute as @a[tag=bw.in] run function bw:player/spawn
scoreboard objectives setdisplay sidebar bw.side
function bw:side/setup
title @a[tag=bw.in] times 5 50 10
title @a[tag=bw.in] subtitle {text:"Protect your bed. Destroy the others.",color:"yellow"}
title @a[tag=bw.in] title {text:"FIGHT!",color:"green",bold:true}
execute as @a[tag=bw.in] at @s run playsound entity.player.levelup master @s
