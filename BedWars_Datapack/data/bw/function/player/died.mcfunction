scoreboard players set @s bw.deaths 0
function bw:util/mine
tag @a remove bw.killer
scoreboard players operation #lh bw.v = @s bw.lhit
execute if score @s bw.lht matches 1.. as @a[tag=bw.in] if score @s bw.id = #lh bw.v run tag @s add bw.killer
scoreboard players set @s bw.lht 0
execute if entity @a[tag=bw.killer,scores={bw.state=1}] run function bw:player/loot
clear @s
effect clear @s
execute if score @s bw.pick matches 2.. run scoreboard players remove @s bw.pick 1
execute if score @s bw.axe matches 2.. run scoreboard players remove @s bw.axe 1
scoreboard players set #fin bw.v 1
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.bed matches 1 run scoreboard players set #fin bw.v 0
data modify storage bw:tmp fin set value '""'
execute if score #fin bw.v matches 1 run data modify storage bw:tmp fin set value '{text:" FINAL KILL!",color:"aqua",bold:true}'
function bw:player/death_msg with storage bw:tmp
execute if score #fin bw.v matches 0 run scoreboard players add @a[tag=bw.killer] bw.kills 1
execute if score #fin bw.v matches 1 run scoreboard players add @a[tag=bw.killer] bw.finals 1
execute as @a[tag=bw.killer] at @s run playsound entity.experience_orb.pickup player @s ~ ~ ~ 1 0.8
execute if score #fin bw.v matches 0 run return run function bw:player/start_respawn
scoreboard players set @s bw.state 3
gamemode spectator @s
execute in bw:arena run tp @s 0 95 0
title @s times 5 60 20
title @s subtitle {text:"You are now a spectator",color:"gray"}
title @s title {text:"ELIMINATED!",color:"red",bold:true}
