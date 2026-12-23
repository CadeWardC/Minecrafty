scoreboard players set #near wl.v 0
execute at @a[tag=wl.prey,limit=1] positioned ~-1.6 ~ ~-1.6 if entity @s[dx=2.2,dy=12,dz=2.2] run scoreboard players set #near wl.v 1
execute if score #near wl.v matches 1 at @s positioned ~ ~-.5 ~ run function wl:mob/try
