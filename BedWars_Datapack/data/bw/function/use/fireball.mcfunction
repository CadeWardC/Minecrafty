scoreboard players set @s bw.ufb 0
execute in bw:arena positioned 0.0 0.0 0.0 run summon marker ^ ^ ^1 {Tags:["bw.vec","bw.ent"]}
execute anchored eyes positioned ^ ^ ^1.2 run summon fireball ~ ~ ~ {ExplosionPower:0b,acceleration_power:0.06d,Tags:["bw.fb","bw.fbn","bw.ent"],Passengers:[{id:"minecraft:marker",Tags:["bw.fbm","bw.fbmn","bw.ent"]}]}
data modify entity @e[type=fireball,tag=bw.fbn,limit=1] Motion set from entity @e[type=marker,tag=bw.vec,limit=1] Pos
data modify entity @e[type=fireball,tag=bw.fbn,limit=1] Owner set from entity @s UUID
scoreboard players operation @e[type=marker,tag=bw.fbmn] bw.id = @s bw.id
scoreboard players set @e[type=marker,tag=bw.fbmn] bw.fuse 120
tag @e[type=fireball,tag=bw.fbn] remove bw.fbn
tag @e[type=marker,tag=bw.fbmn] remove bw.fbmn
kill @e[type=marker,tag=bw.vec]
playsound entity.ghast.shoot player @a ~ ~ ~ 1 1
