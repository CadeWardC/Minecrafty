scoreboard players set #lit bw.v 1
setblock ~ ~ ~ air
summon tnt ~ ~ ~ {fuse:100s,Tags:["bw.tnt","bw.tntn","bw.ent"]}
scoreboard players operation @e[type=tnt,tag=bw.tntn] bw.id = @s bw.id
scoreboard players set @e[type=tnt,tag=bw.tntn] bw.fuse 52
tag @e[type=tnt] remove bw.tntn
playsound entity.tnt.primed block @a ~ ~ ~
