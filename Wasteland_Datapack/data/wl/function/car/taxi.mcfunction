execute if score #gas wl.v matches 1 run function wl:car/gas
execute if score #gas wl.v matches -1 run function wl:car/reverse
execute if score #gas wl.v matches 0 run function wl:car/roll
execute if score @s wl.spd > #max wl.v run scoreboard players remove @s wl.spd 30
execute unless score @s wl.spd matches 0 run function wl:car/steer
scoreboard players set @s wl.pit 0
execute if score #ok wl.v matches 0 run return 0
execute if score @s wl.spd < #stall wl.v run return 0
execute if score #climb wl.v matches -1 run return 0
execute if score #climb wl.v matches 1 run return run scoreboard players set @s wl.pit -80
# only with W, or a landing while looking up would bounce
execute if score #gas wl.v matches 1 if score #lookp wl.v matches ..-50 run scoreboard players set @s wl.pit -80
