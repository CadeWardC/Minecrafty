scoreboard players remove @s wl.many 1
execute if score @s wl.many matches ..0 run scoreboard players set @s wl.many 0
summon minecraft:item ~ ~.9 ~ {PickupDelay:5,Motion:[0d,0.1d,0d],Item:{"id": "minecraft:bone_meal", "count": 6}}
