tag @s add bw.bb
summon marker ~ ~ ~ {Tags:["bw.bbm","bw.bbn","bw.ent"]}
scoreboard players set #et2 bw.v 0
execute on origin run scoreboard players operation #et2 bw.v = @s bw.team
scoreboard players operation @e[type=marker,tag=bw.bbn] bw.team = #et2 bw.v
ride @e[type=marker,tag=bw.bbn,limit=1] mount @s
tag @e[type=marker,tag=bw.bbn] remove bw.bbn
