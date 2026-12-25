scoreboard players operation #pid wl.v = @s wl.pid
execute if score @s wl.gad matches 1 if items entity @s weapon.mainhand minecraft:music_disc_5[minecraft:custom_data~{wl:"rc_car"}] run function wl:gad/battery_rc_car
execute if score @s wl.gad matches 2 if items entity @s weapon.mainhand minecraft:music_disc_5[minecraft:custom_data~{wl:"drone"}] run function wl:gad/battery_drone
scoreboard players set @s wl.gad 0
tag @s remove wl.remote
execute if entity @s[gamemode=spectator] run spectate
execute as @e[tag=wl.gadget] if score @s wl.pid = #pid wl.v run function wl:gad/away
execute if score @s wl.gm matches 0 run gamemode survival
execute if score @s wl.gm matches 1 run gamemode creative
execute if score @s wl.gm matches 2 run gamemode adventure
execute store result storage wl:gad t.pid int 1 run scoreboard players get @s wl.pid
function wl:gad/find with storage wl:gad t
function wl:gad/home with storage wl:gad t
