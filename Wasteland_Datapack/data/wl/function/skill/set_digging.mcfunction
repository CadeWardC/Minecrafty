scoreboard players operation @s wl.on_digging = @s wl.digging
attribute @s minecraft:block_break_speed modifier remove wl:dig
execute if score @s wl.digging matches ..0 run return 0
scoreboard players set #m wl.v 8
scoreboard players operation #m wl.v *= @s wl.digging
execute store result storage wl:skill a.dig double 0.001 run scoreboard players get #m wl.v
function wl:skill/put_digging with storage wl:skill a
