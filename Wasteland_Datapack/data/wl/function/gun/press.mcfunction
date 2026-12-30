scoreboard players operation @s wl.was = @s wl.eye
execute if score @s wl.shot matches 1.. if score #auto wl.v matches 1 if score #own wl.v matches 0 if predicate wl:sneaking run return run function wl:gun/mode_next
execute if score #auto wl.v matches 1 if score #own wl.v matches 0 if predicate wl:sneaking run function wl:gun/ready
execute if score @s wl.rl matches 1.. run return run function wl:gun/reload_use
execute if score #ammo wl.v matches ..0 unless score @s wl.rl matches 1.. at @s run function wl:gun/hud
execute if score #ammo wl.v matches ..0 unless score @s wl.rl matches 1.. if score #left_ammo wl.v matches 1.. at @s run return run function wl:gun/reload_start
function wl:gun/save_slot
execute if score @s wl.eye matches 1 run return run scoreboard players set @s wl.eye 0
scoreboard players set @s wl.eye 1
