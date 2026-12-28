advancement revoke @s only wl:use_rc_car
execute if score @s wl.th matches 1.. run return 0
scoreboard players set @s wl.th 20
execute if entity @s[tag=wl.remote] run return 0
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{wl:"rc_car"}] run return run title @s actionbar {"text": "Hold it in your main hand", "color": "yellow"}
scoreboard players set #d wl.v 0
execute store result score #d wl.v run data get entity @s SelectedItem.components."minecraft:damage"
scoreboard players set #b wl.v 60
scoreboard players operation #b wl.v -= #d wl.v
execute if score #b wl.v matches ..1 run return run title @s actionbar {"text": "The battery is empty. Carry it to a running Charging Station", "color": "red"}
scoreboard players set #in wl.v 0
execute on vehicle run scoreboard players set #in wl.v 1
execute if score #in wl.v matches 1 run return run title @s actionbar {"text": "Get out first", "color": "yellow"}
scoreboard players operation @s wl.bat = #b wl.v
scoreboard players set @s wl.gad 1
execute at @s run function wl:gad/begin
