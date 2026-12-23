execute if score #gas wl.v matches 1 if score @s wl.spd < #max wl.v run scoreboard players operation @s wl.spd += #accel wl.v
execute if score #gas wl.v matches -1 run scoreboard players remove @s wl.spd 14
execute if score #gas wl.v matches 0 run scoreboard players remove @s wl.spd 4
execute if score @s wl.spd > #max wl.v run scoreboard players remove @s wl.spd 4
scoreboard players operation #to wl.v = #lookp wl.v
execute if score #to wl.v matches -40..40 run scoreboard players set #to wl.v 0
execute if score #climb wl.v matches 1 run scoreboard players set #to wl.v -250
execute if score #climb wl.v matches -1 run scoreboard players set #to wl.v 250
execute if score #to wl.v matches ..-350 run scoreboard players set #to wl.v -350
execute if score #to wl.v matches 550.. run scoreboard players set #to wl.v 550
execute if score #driver wl.v matches 0 run scoreboard players set #to wl.v 100
execute if score @s wl.spd < #stall wl.v if score #to wl.v matches ..250 run scoreboard players set #to wl.v 250
execute if score @s wl.hp matches ..0 run scoreboard players set #to wl.v 550
scoreboard players operation #d wl.v = #to wl.v
scoreboard players operation #d wl.v -= @s wl.pit
execute if score #d wl.v matches 25.. run scoreboard players set #d wl.v 25
execute if score #d wl.v matches ..-25 run scoreboard players set #d wl.v -25
scoreboard players operation @s wl.pit += #d wl.v
# downhill it gains speed, uphill it loses some
scoreboard players operation #a wl.v = @s wl.pit
scoreboard players operation #a wl.v *= #slope wl.v
scoreboard players operation #a wl.v /= #573 wl.v
scoreboard players operation @s wl.spd += #a wl.v
scoreboard players operation #a wl.v = #max wl.v
execute if score @s wl.hp matches ..0 run scoreboard players set #a wl.v 1000
scoreboard players operation #a wl.v *= #dive wl.v
scoreboard players operation #a wl.v /= #100 wl.v
execute if score @s wl.spd > #a wl.v run scoreboard players operation @s wl.spd = #a wl.v
execute if score @s wl.spd matches ..0 run scoreboard players set @s wl.spd 0
function wl:car/turn
