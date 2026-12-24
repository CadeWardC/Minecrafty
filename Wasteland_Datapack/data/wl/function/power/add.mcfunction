tag @s add wl.sum
execute if entity @s[tag=wl.d_generator,tag=wl.on] run return run scoreboard players add #make wl.v 100
execute if entity @s[tag=wl.d_solar,tag=wl.on] run return run scoreboard players add #make wl.v 20
execute if entity @s[tag=wl.d_bank] run return run function wl:power/add_bank
execute if entity @s[tag=wl.d_lamp] run return run scoreboard players add #use wl.v 5
execute if entity @s[tag=wl.d_spotlight] run return run scoreboard players add #use wl.v 15
execute if entity @s[tag=wl.d_fence] run return run scoreboard players add #use wl.v 2
execute if entity @s[tag=wl.d_turret] run return run scoreboard players add #use wl.v 20
