advancement revoke @s only wl:use_gun
scoreboard players operation #was wl.v = @s wl.hold
scoreboard players set @s wl.hold 2
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{}}] run return 0
function wl:gun/read
execute if score #sniper wl.v matches 1 run return run function wl:gun/scoping
# a new press: up to the eyes, or down again. An empty gun loads first
execute if score #was wl.v matches 1.. run return run function wl:gun/holding
scoreboard players set @s wl.held 0
function wl:gun/press
