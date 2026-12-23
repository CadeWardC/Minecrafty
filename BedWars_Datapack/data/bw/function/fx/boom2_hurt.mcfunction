execute if entity @s[tag=bw.src] run return run damage @s 4 minecraft:explosion
execute if entity @a[tag=bw.src] run return run damage @s 8 minecraft:player_explosion by @a[tag=bw.src,limit=1]
damage @s 8 minecraft:explosion
