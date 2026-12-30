tag @s remove wl.new
scoreboard players operation @s wl.rope = #rope wl.v
scoreboard players set @s wl.age 240
scoreboard players set @s wl.hp 0
scoreboard players set @s wl.pw 0
scoreboard players set @s wl.len 17000
execute at @s if entity @a[tag=wl.prey,distance=..16] run scoreboard players set @s wl.len 16000
execute at @s if entity @a[tag=wl.prey,distance=..15] run scoreboard players set @s wl.len 15000
execute at @s if entity @a[tag=wl.prey,distance=..14] run scoreboard players set @s wl.len 14000
execute at @s if entity @a[tag=wl.prey,distance=..13] run scoreboard players set @s wl.len 13000
execute at @s if entity @a[tag=wl.prey,distance=..12] run scoreboard players set @s wl.len 12000
execute at @s if entity @a[tag=wl.prey,distance=..11] run scoreboard players set @s wl.len 11000
execute at @s if entity @a[tag=wl.prey,distance=..10] run scoreboard players set @s wl.len 10000
execute at @s if entity @a[tag=wl.prey,distance=..9] run scoreboard players set @s wl.len 9000
execute at @s if entity @a[tag=wl.prey,distance=..8] run scoreboard players set @s wl.len 8000
execute at @s if entity @a[tag=wl.prey,distance=..7] run scoreboard players set @s wl.len 7000
execute at @s if entity @a[tag=wl.prey,distance=..6] run scoreboard players set @s wl.len 6000
execute at @s if entity @a[tag=wl.prey,distance=..5] run scoreboard players set @s wl.len 5000
execute at @s if entity @a[tag=wl.prey,distance=..4] run scoreboard players set @s wl.len 4000
execute at @s if entity @a[tag=wl.prey,distance=..3] run scoreboard players set @s wl.len 3000
execute at @s if entity @a[tag=wl.prey,distance=..2] run scoreboard players set @s wl.len 2000
