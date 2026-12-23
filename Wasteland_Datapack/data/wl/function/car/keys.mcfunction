tag @s add wl.driver
scoreboard players set #driver wl.v 1
execute if predicate wl:key_forward run scoreboard players set #gas wl.v 1
execute if predicate wl:key_backward run scoreboard players set #gas wl.v -1
execute if predicate wl:key_left run scoreboard players remove #turn wl.v 1
execute if predicate wl:key_right run scoreboard players add #turn wl.v 1
execute if predicate wl:key_jump run scoreboard players set #climb wl.v 1
execute if predicate wl:key_sprint run scoreboard players set #climb wl.v -1
execute store result score #look wl.v run data get entity @s Rotation[0] 10
execute store result score #lookp wl.v run data get entity @s Rotation[1] 10
