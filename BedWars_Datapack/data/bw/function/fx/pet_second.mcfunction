scoreboard players remove @s bw.life 1
execute if score @s bw.life matches ..0 run return run kill @s
execute unless entity @s[tag=bw.golem] run return 0
# Provoke the golem at the nearest enemy
scoreboard players operation #mt bw.v = @s bw.team
tag @a remove bw.tgt
execute as @a[tag=bw.in,scores={bw.state=1},distance=..14] unless score @s bw.team = #mt bw.v run tag @s add bw.tgt
execute if entity @a[tag=bw.tgt] run damage @s 0.01 minecraft:mob_attack by @a[tag=bw.tgt,sort=nearest,limit=1]
