scoreboard players operation #pow wl.v = @s wl.dig
scoreboard players set #dug wl.v 0
execute store result score #dy wl.v run data get entity @a[tag=wl.prey,limit=1] Pos[1] 10
scoreboard players operation #dy wl.v -= #y wl.v
execute facing entity @a[tag=wl.prey,limit=1] feet rotated ~ 0 positioned ~ ~.1 ~ run function wl:mob/dig_way
