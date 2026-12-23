scoreboard players set #ride wl.v 0
execute on vehicle run scoreboard players set #ride wl.v 1
execute if score #ride wl.v matches 0 run return run kill @s
execute on vehicle if entity @s[tag=!wl.boomed] unless data entity @s {DeathTime:0s} at @s run function wl:mob/pop
