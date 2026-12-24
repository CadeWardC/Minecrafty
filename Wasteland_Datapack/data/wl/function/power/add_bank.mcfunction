scoreboard players add #banks wl.v 1
scoreboard players operation #store wl.v += @s wl.store
execute if entity @s[tag=wl.dry] run scoreboard players set #dry wl.v 1
