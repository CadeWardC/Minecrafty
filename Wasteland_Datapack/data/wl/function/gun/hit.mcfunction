execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{}}] run return 0
function wl:gun/read
# empty with a bayonet: a stab that hit something is only a stab
execute if score #ammo wl.v matches ..0 if data storage wl:gun h{mz:"bayonet"} if score @s wl.knifed matches 1.. run return run scoreboard players set @s wl.knifed 0
execute if score @s wl.tap matches 1.. if score #auto wl.v matches 1 if score #own wl.v matches 0 if predicate wl:sneaking run return run function wl:gun/mode_next
execute if predicate wl:sneaking run scoreboard players set @s wl.shot 4
execute if score #auto wl.v matches 0 at @s run return run function wl:gun/try_fire
function wl:gun/mode_get
execute if score #mode wl.v matches 2 at @s run return run function wl:gun/try_single
# a burst ends by itself. Guns that keep firing: one hit starts them, the next one stops them
execute if score #mode wl.v matches 1 if score @s wl.auto matches 1 run return 0
execute if score #mode wl.v matches 1 if score @s wl.cd matches 1.. run return 0
execute if score @s wl.auto matches 1 run return run scoreboard players set @s wl.auto 0
execute if score #ammo wl.v matches ..0 at @s run return run function wl:gun/try_fire
function wl:gun/save_slot
scoreboard players set @s wl.auto 1
scoreboard players set @s wl.burst 0
execute if score #mode wl.v matches 1 run scoreboard players set @s wl.burst 3
scoreboard players set @s wl.spin 0
execute if score #own wl.v matches 2 unless score @s wl.rl matches 1.. at @s run playsound wl:spin player @a ~ ~ ~ 1.5
execute unless score #own wl.v matches 2 at @s run function wl:gun/auto
