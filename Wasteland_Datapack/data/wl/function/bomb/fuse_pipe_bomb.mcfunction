execute if score @s wl.age matches ..0 run kill @e[type=minecraft:bat,tag=wl.lure,distance=..2]
execute if score @s wl.age matches ..0 run return run function wl:bomb/land_pipe_bomb
execute if block ~ ~-.4 ~ #wl:bullet_pass run tp @s ~ ~-.4 ~
execute unless block ~ ~-.4 ~ #wl:bullet_pass if block ~ ~-.15 ~ #wl:bullet_pass run tp @s ~ ~-.1 ~
execute at @s run tp @e[type=minecraft:bat,tag=wl.lure,distance=..2,limit=1,sort=nearest] ~ ~ ~
scoreboard players set #12 wl.v 12
scoreboard players operation #r wl.v = @s wl.age
execute if score @s wl.age matches 51.. run scoreboard players operation #r wl.v %= #12 wl.v
execute if score @s wl.age matches 21..50 run scoreboard players operation #r wl.v %= #6 wl.v
execute if score @s wl.age matches ..20 run scoreboard players operation #r wl.v %= #3 wl.v
execute if score #r wl.v matches 0 run playsound minecraft:block.note_block.bit player @a ~ ~ ~ 2 2
execute if score #r wl.v matches 0 run particle minecraft:dust{color:[1f,.1f,.1f],scale:1.2f} ~ ~.4 ~ .05 .05 .05 0 3
scoreboard players operation #r wl.v = @s wl.age
scoreboard players operation #r wl.v %= #10 wl.v
execute if score #r wl.v matches 0 as @e[type=#wl:diggers,tag=wl.z,tag=!wl.asleep,distance=..28,limit=24,sort=nearest] run function wl:bomb/lure
execute if score #r wl.v matches 5 as @e[type=#wl:diggers,tag=wl.lured,distance=..34] run function wl:bomb/lured
