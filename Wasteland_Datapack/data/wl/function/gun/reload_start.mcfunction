execute if score @s wl.rl matches 1.. run return 0
function wl:gun/choose
execute if score #swap wl.v matches 0 if score #ammo wl.v >= #mag wl.v run return 0
function wl:gun/count_ammo
execute if score #left_ammo wl.v matches ..0 run return run function wl:gun/hud
function wl:skill/reload
scoreboard players operation @s wl.rl = #reload wl.v
scoreboard players set @s wl.aimt 0
scoreboard players set @s wl.auto 0
scoreboard players set @s wl.q 0
scoreboard players operation @s wl.rk = #shells wl.v
# down from the eyes for as long as it takes
execute if score @s wl.eye matches 1 run scoreboard players set @s wl.back 1
scoreboard players set @s wl.eye 0
function wl:gun/save_slot
playsound wl:reload_start player @a ~ ~ ~ .8
function wl:gun/hud
