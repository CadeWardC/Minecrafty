execute store result score #y wl.v run data get entity @s Pos[1] 100
scoreboard players operation #from wl.v = @s wl.id
execute as @e[type=minecraft:marker,tag=wl.ze,distance=..49] if score @s wl.to = #from wl.v run function wl:zip/lower
execute unless entity @e[type=minecraft:marker,tag=wl.ze,tag=wl.cand] run return run title @a[tag=wl.who] actionbar {"text": "The other end is higher. Ride from up there", "color": "yellow"}
execute at @a[tag=wl.who,limit=1] rotated ~ 0 positioned ^ ^ ^40 run tag @e[type=minecraft:marker,tag=wl.ze,tag=wl.cand,limit=1,sort=nearest] add wl.goal
tag @e[type=minecraft:marker,tag=wl.ze] remove wl.cand
execute facing entity @e[type=minecraft:marker,tag=wl.ze,tag=wl.goal,limit=1] feet positioned ^ ^ ^1 positioned ~ ~-1.1 ~ run function wl:zip/seat
tag @e[type=minecraft:marker,tag=wl.ze] remove wl.goal
