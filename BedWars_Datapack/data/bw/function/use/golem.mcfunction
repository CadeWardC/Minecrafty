scoreboard players set @s bw.ugo 0
summon iron_golem ~ ~ ~ {Tags:["bw.pet","bw.petn","bw.golem","bw.ent"],PersistenceRequired:1b,DeathLootTable:"minecraft:empty",Silent:1b}
scoreboard players operation @e[tag=bw.petn] bw.team = @s bw.team
scoreboard players set @e[tag=bw.petn] bw.life 240
execute as @e[tag=bw.petn] run function bw:util/join
tag @e[tag=bw.petn] remove bw.petn
playsound entity.iron_golem.repair player @a ~ ~ ~
