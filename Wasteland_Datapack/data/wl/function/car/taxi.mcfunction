execute if score #gas wl.v matches 1 run function wl:car/gas
execute if score #gas wl.v matches -1 run function wl:car/reverse
execute if score #gas wl.v matches 0 run function wl:car/roll
execute if score @s wl.spd > #max wl.v run scoreboard players remove @s wl.spd 20
execute unless score @s wl.spd matches 0 run function wl:car/steer
# taking off: the nose comes up first, then the wheels
execute if score @s wl.pit matches 51.. run scoreboard players set @s wl.pit 50
scoreboard players set #to wl.v 0
execute if score #climb wl.v matches 1 run scoreboard players set #to wl.v -80
# only with W, or a landing while looking up would bounce
execute if score #climb wl.v matches 0 if score #gas wl.v matches 1 if score #lookp wl.v matches ..-50 run scoreboard players set #to wl.v -80
execute if score #ok wl.v matches 0 run scoreboard players set #to wl.v 0
execute if score @s wl.spd < #stall wl.v run scoreboard players set #to wl.v 0
function wl:car/agility
scoreboard players set #m wl.v 1
execute if score #to wl.v matches 0 run scoreboard players set #n wl.v 15
execute if score #to wl.v matches 0 run scoreboard players set #m wl.v 2
scoreboard players set #off wl.v 0
execute if score #to wl.v matches -80 run scoreboard players set #off wl.v 1
scoreboard players operation #v wl.v = @s wl.pit
scoreboard players operation #r wl.v = @s wl.rate
scoreboard players operation #by wl.v = #n wl.v
scoreboard players operation #j wl.v = #m wl.v
scoreboard players set #k wl.v 8
function wl:car/ease
scoreboard players operation @s wl.pit = #v wl.v
scoreboard players operation @s wl.rate = #r wl.v
execute unless score @s wl.pit matches ..-60 run scoreboard players set #off wl.v 0
