advancement revoke @s only wl:use_gun
scoreboard players operation #was wl.v = @s wl.hold
scoreboard players set @s wl.hold 2
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{}}] run return 0
execute if score #was wl.v matches 1.. if score @s wl.cd matches 1.. unless score @s wl.aimt matches 1.. run return 0
function wl:gun/read
execute if score #sniper wl.v matches 1 run return run function wl:gun/scoping
execute if score #auto wl.v matches 0 if score #was wl.v matches 1.. run return 0
execute at @s run function wl:gun/try_fire
