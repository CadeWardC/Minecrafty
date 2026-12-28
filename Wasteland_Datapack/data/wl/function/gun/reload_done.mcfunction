function wl:gun/read
function wl:skill/reload
function wl:gun/choose
function wl:gun/count_ammo
execute if score #left_ammo wl.v matches 1.. if score #swap wl.v matches 1 run function wl:gun/unload
scoreboard players operation #n wl.v = #mag wl.v
scoreboard players operation #n wl.v -= #ammo wl.v
execute if score #shells wl.v matches 1 if score #n wl.v matches 2.. run scoreboard players set #n wl.v 1
execute if score #n wl.v > #left_ammo wl.v run scoreboard players operation #n wl.v = #left_ammo wl.v
execute if score #n wl.v matches ..0 run function wl:gun/reload_end
execute if score #n wl.v matches ..0 run return run function wl:gun/hud
execute store result storage wl:gun t.n int 1 run scoreboard players get #n wl.v
function wl:gun/take_ammo with storage wl:gun t
scoreboard players operation #ammo wl.v += #n wl.v
scoreboard players operation #left_ammo wl.v -= #n wl.v
function wl:gun/write
# shotguns go on with the next shell
execute if score #shells wl.v matches 1 if score #ammo wl.v < #mag wl.v if score #left_ammo wl.v matches 1.. run scoreboard players operation @s wl.rl = #reload wl.v
execute if score @s wl.rl matches 1.. run playsound wl:shell player @a ~ ~ ~ .8
execute unless score @s wl.rl matches 1.. run playsound wl:reload_end player @a ~ ~ ~ .8
execute unless score @s wl.rl matches 1.. run function wl:gun/reload_end
function wl:gun/hud
