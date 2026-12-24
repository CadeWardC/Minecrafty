execute store result score #ago wl.v run data get entity @s HurtTime
execute if score #ago wl.v matches ..0 run return 0
scoreboard players set #mine wl.v 0
execute on attacker if entity @s[tag=wl.me] run scoreboard players set #mine wl.v 1
execute if score #mine wl.v matches 0 run return 0
scoreboard players set #hit wl.v 1
tag @s add wl.struck
