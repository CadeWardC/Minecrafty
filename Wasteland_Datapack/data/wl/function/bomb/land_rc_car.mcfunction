scoreboard players operation #pid wl.v = @s wl.pid
execute as @a if score @s wl.pid = #pid wl.v run tag @s add wl.shooter

particle minecraft:explosion_emitter ~ ~.3 ~
playsound minecraft:entity.generic.explode player @a ~ ~ ~ 4 .9
scoreboard players set #gx wl.v 0
execute as @e[type=#wl:hostile,tag=!wl.pet,distance=..2.75] run function wl:bomb/hit {n:60}
execute as @e[type=#wl:hostile,tag=!wl.pet,distance=2.75..5.5] run function wl:bomb/hit {n:36}
execute as @a[distance=..2.75,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run damage @s 12 wl:blast
execute as @a[distance=2.75..5.5,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run damage @s 6 wl:blast
execute as @e[type=minecraft:pig,tag=wl.car,distance=..5.5] run scoreboard players remove @s wl.hp 20
execute if score #gx wl.v matches 1.. as @a[tag=wl.shooter,limit=1] run function wl:skill/shot

scoreboard players set #noise wl.v 64
execute as @a[tag=wl.shooter,limit=1] at @s run function wl:gun/noise
tag @a[tag=wl.shooter] remove wl.shooter
kill @s
