execute if items entity @s contents * unless items entity @s contents *[minecraft:custom_data~{wl:"rifled_barrel"}] run function wl:gw/back
scoreboard players set #m wl.v 0
execute store result score #m wl.v if items entity @s contents *
scoreboard players set #n wl.v 2
scoreboard players operation #n wl.v -= #m wl.v
execute if score #n wl.v matches ..0 run return 0
execute store result storage wl:gw n int 1 run scoreboard players get #n wl.v
function wl:gw/pull_rifled_barrel with storage wl:gw
