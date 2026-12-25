scoreboard players add @s wl.age 1
scoreboard players set #ok wl.v 0
execute on passengers run scoreboard players set #ok wl.v 1
execute if score #ok wl.v matches 0 run return run kill @s
scoreboard players operation #from wl.v = @s wl.to
scoreboard players set #ok wl.v 0
execute positioned ~ ~1.1 ~ as @e[type=minecraft:marker,tag=wl.ze,distance=..1.7] if score @s wl.to = #from wl.v run scoreboard players set #ok wl.v 1
execute if score #ok wl.v matches 1 run return run function wl:zip/off
execute positioned ^ ^ ^.9 unless block ~ ~ ~ #wl:bullet_pass run return run function wl:zip/off
execute if score @s wl.age matches ..1 run tp @s ^ ^ ^0.2
execute if score @s wl.age matches 2..3 run tp @s ^ ^ ^0.25
execute if score @s wl.age matches 4..5 run tp @s ^ ^ ^0.3
execute if score @s wl.age matches 6..7 run tp @s ^ ^ ^0.35
execute if score @s wl.age matches 8..9 run tp @s ^ ^ ^0.4
execute if score @s wl.age matches 10..11 run tp @s ^ ^ ^0.45
execute if score @s wl.age matches 12..13 run tp @s ^ ^ ^0.5
execute if score @s wl.age matches 14..15 run tp @s ^ ^ ^0.55
execute if score @s wl.age matches 16..17 run tp @s ^ ^ ^0.6
execute if score @s wl.age matches 18..19 run tp @s ^ ^ ^0.65
execute if score @s wl.age matches 20..21 run tp @s ^ ^ ^0.7
execute if score @s wl.age matches 22..23 run tp @s ^ ^ ^0.75
execute if score @s wl.age matches 24.. run tp @s ^ ^ ^0.8
execute if predicate wl:one_in_4 run playsound minecraft:block.chain.step player @a ~ ~ ~ .7 1.8
