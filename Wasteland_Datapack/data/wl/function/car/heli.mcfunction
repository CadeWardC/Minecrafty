execute if score #gnd wl.v matches 1 if score #max wl.v matches 120.. run scoreboard players set #max wl.v 120
execute if score #gas wl.v matches -1 if score #lookp wl.v matches 450.. run scoreboard players set #climb wl.v -1
execute if score #gas wl.v matches -1 if score #lookp wl.v matches 450.. run scoreboard players set #gas wl.v 0
execute if score #gas wl.v matches 1 run function wl:car/gas
execute if score #gas wl.v matches -1 run function wl:car/reverse
scoreboard players set #to wl.v 0
execute if score #gas wl.v matches 0 run function wl:car/float
execute if score @s wl.spd > #max wl.v run scoreboard players remove @s wl.spd 20
# up and down: Space and Ctrl, or by looking up or down while flying on
scoreboard players set #to wl.v 0
scoreboard players operation #a wl.v = #lookp wl.v
execute if score #a wl.v matches 1.. run scoreboard players remove #a wl.v 100
execute if score #lookp wl.v matches ..-1 run scoreboard players add #a wl.v 100
execute if score #lookp wl.v matches -100..100 run scoreboard players set #a wl.v 0
scoreboard players operation #a wl.v *= #up wl.v
scoreboard players operation #a wl.v /= #400 wl.v
execute if score #gas wl.v matches 1 run scoreboard players operation #to wl.v -= #a wl.v
execute if score #climb wl.v matches 1 run scoreboard players operation #to wl.v = #up wl.v
scoreboard players operation #a wl.v = #up wl.v
scoreboard players operation #a wl.v *= #-1 wl.v
execute if score #climb wl.v matches -1 run scoreboard players operation #to wl.v = #a wl.v
execute if score #to wl.v > #up wl.v run scoreboard players operation #to wl.v = #up wl.v
execute if score #to wl.v < #a wl.v run scoreboard players operation #to wl.v = #a wl.v
execute if score #to wl.v matches ..-280 run scoreboard players set #to wl.v -280
# nobody flying it: it comes down by itself
execute if score #driver wl.v matches 0 run scoreboard players set #to wl.v -250
execute if score @s wl.fuel matches ..0 run scoreboard players set #to wl.v -450
execute if score @s wl.hp matches ..0 run scoreboard players set #to wl.v -900
scoreboard players set #falls wl.v 0
execute if score @s wl.fuel matches ..0 run scoreboard players set #falls wl.v 1
execute if score @s wl.hp matches ..0 run scoreboard players set #falls wl.v 1
# close to the ground it slows down by itself
execute if score #gnd wl.v matches 0 if score #falls wl.v matches 0 if score #to wl.v matches ..-1 run function wl:car/hug
execute if score #falls wl.v matches 0 if score #to wl.v matches 1.. run function wl:car/lift_off
execute if score #gnd wl.v matches 1 run function wl:car/skids
execute unless score #gnd wl.v matches 1 run function wl:car/rise
execute if score #gnd wl.v matches 1 if score #to wl.v matches 1.. run function wl:car/rise
execute if score #gnd wl.v matches 0 run function wl:car/turn
scoreboard players operation @s wl.hs = @s wl.spd
scoreboard players operation @s wl.pit = @s wl.spd
scoreboard players operation @s wl.pit *= #tilt wl.v
scoreboard players operation @s wl.pit /= #1000 wl.v
execute if score #gnd wl.v matches 1 run scoreboard players set @s wl.pit 0
