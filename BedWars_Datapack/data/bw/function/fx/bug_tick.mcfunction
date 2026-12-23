scoreboard players set #r bw.v 0
execute on vehicle run scoreboard players set #r bw.v 1
execute if score #r bw.v matches 1 run return 0
summon silverfish ~ ~ ~ {Tags:["bw.pet","bw.petn","bw.bug","bw.ent"],PersistenceRequired:1b,DeathLootTable:"minecraft:empty"}
scoreboard players operation @e[tag=bw.petn] bw.team = @s bw.team
scoreboard players set @e[tag=bw.petn] bw.life 15
execute as @e[tag=bw.petn] run function bw:util/join
tag @e[tag=bw.petn] remove bw.petn
kill @s
