execute unless entity @a[tag=wl.prey,distance=0..34] run return 0
$scoreboard players set @s wl.pw $(wait)
execute store result score #h wl.v run data get entity @s Health
execute store result score #m wl.v run attribute @s minecraft:max_health get .5
execute if score #h wl.v < #m wl.v run scoreboard players remove @s wl.pw 2
playsound minecraft:entity.lightning_bolt.thunder hostile @a ~ ~ ~ 3 1.6
execute at @a[distance=..34,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run function wl:boss/clouds
