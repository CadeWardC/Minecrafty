advancement revoke @s only wl:use_gun
scoreboard players operation #was wl.v = @s wl.hold
scoreboard players set @s wl.hold 2
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{}}] run return 0
function wl:gun/read
execute if score #sniper wl.v matches 1 run return run function wl:gun/scoping
# a new press: up to the eyes, or down again. An empty gun loads first
execute if score #was wl.v matches 1.. run return 0
execute if score @s wl.rl matches 1.. run return run function wl:gun/reload_use
execute if score #ammo wl.v matches ..0 unless score @s wl.rl matches 1.. at @s run function wl:gun/hud
execute if score #ammo wl.v matches ..0 unless score @s wl.rl matches 1.. if score #left_ammo wl.v matches 1.. at @s run return run function wl:gun/reload_start
function wl:gun/save_slot
execute if score @s wl.eye matches 1 if score @s wl.tap matches 1.. if score #auto wl.v matches 1 if score #own wl.v matches 0 run return run function wl:gun/mode_next
execute if score @s wl.eye matches 1 run return run scoreboard players set @s wl.eye 0
scoreboard players set @s wl.eye 1
scoreboard players set @s wl.tap 16
