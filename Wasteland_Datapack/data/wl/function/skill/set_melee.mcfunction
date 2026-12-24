scoreboard players operation @s wl.on_melee = @s wl.melee
attribute @s minecraft:attack_damage modifier remove wl:strength
attribute @s minecraft:attack_knockback modifier remove wl:shove
execute if score @s wl.melee matches ..0 run return 0
scoreboard players set #m wl.v 10
scoreboard players operation #m wl.v *= @s wl.melee
execute store result storage wl:skill a.strength double 0.001 run scoreboard players get #m wl.v
scoreboard players set #m wl.v 20
scoreboard players operation #m wl.v *= @s wl.melee
execute store result storage wl:skill a.shove double 0.0008 run scoreboard players get #m wl.v
function wl:skill/put_melee with storage wl:skill a
