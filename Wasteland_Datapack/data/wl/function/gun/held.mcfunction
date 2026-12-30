scoreboard players set @s wl.on 1
scoreboard players set @s wl.knifed 0
# a gun from before 0.10 knows nothing about hitting
execute unless items entity @s weapon.mainhand *[minecraft:piercing_weapon] run function wl:gun/renew
execute if items entity @s weapon.mainhand minecraft:warped_fungus_on_a_stick run function wl:gun/held_down
scoreboard players set #low wl.v 0
execute if predicate wl:sneaking run scoreboard players set #low wl.v 1
execute if score #low wl.v matches 1 if score @s wl.low matches 0 run function wl:gun/crouch
scoreboard players operation @s wl.low = #low wl.v
execute if score @s wl.aim matches 1 run function wl:gun/check_slot
execute if score @s wl.aim matches 0 if score @s wl.auto matches 1 run function wl:gun/check_slot
execute if score @s wl.aim matches 0 if score @s wl.rl matches 1.. run function wl:gun/check_slot
execute if score @s wl.aim matches 0 unless score @s wl.rl matches 1.. if score @s wl.aimt matches 1.. run function wl:gun/check_slot
execute if score @s wl.aim matches 1 run scoreboard players add @s wl.steady 1
scoreboard players operation #aiming wl.v = @s wl.eye
execute unless score @s wl.aim = #aiming wl.v run function wl:gun/aim_change
execute if score @s wl.aim matches 1 if score @s wl.up matches ..3 if score @s wl.rf matches 0 run function wl:gun/raise
execute if score @s wl.aim matches 0 if score @s wl.up matches 1.. run function wl:gun/lower
execute if score @s wl.up matches 0 if score @s wl.rf matches 0 if items entity @s weapon.mainhand *[minecraft:custom_model_data] run function wl:gun/down
execute if score @s wl.rl matches 1.. run function wl:gun/reload_tick
execute if score @s wl.up matches 0 if score @s wl.rl matches 1.. run function wl:gun/frame
execute if score @s wl.rf matches 1.. unless score @s wl.rl matches 1.. run function wl:gun/frame_back
execute if score @s wl.q matches 1 unless score @s wl.cd matches 1.. at @s run function wl:gun/queued
execute if score @s wl.auto matches 1 run function wl:gun/auto
execute if score @s wl.aimt matches 1.. if score @s wl.hold matches 0 run function wl:gun/release
execute if score #even wl.v matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{rail:"flashlight"}}] unless score @s wl.nolamp matches 1 run function wl:gun/torch
execute if score #even wl.v matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{rail:"laser"}}] run function wl:gun/laser
scoreboard players remove @s wl.hud 1
execute unless score @s wl.hud matches 1.. run function wl:gun/hud_refresh
