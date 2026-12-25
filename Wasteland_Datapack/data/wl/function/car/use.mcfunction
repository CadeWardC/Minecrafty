execute if entity @s[tag=wl.t_bike] run function wl:car/stats_bike
execute if entity @s[tag=wl.t_buggy] run function wl:car/stats_buggy
execute if entity @s[tag=wl.t_muscle] run function wl:car/stats_muscle
execute if entity @s[tag=wl.t_truck] run function wl:car/stats_truck
execute if entity @s[tag=wl.t_van] run function wl:car/stats_van
execute if entity @s[tag=wl.t_armored] run function wl:car/stats_armored
execute if entity @s[tag=wl.t_ebike] run function wl:car/stats_ebike
execute if entity @s[tag=wl.t_ecar] run function wl:car/stats_ecar
execute if entity @s[tag=wl.t_heli] run function wl:car/stats_heli
execute if entity @s[tag=wl.t_chopper] run function wl:car/stats_chopper
execute if entity @s[tag=wl.t_plane] run function wl:car/stats_plane
execute if entity @s[tag=wl.t_cargo] run function wl:car/stats_cargo
execute if entity @s[tag=wl.broken] run return run function wl:car/revive
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:music_disc_5[minecraft:custom_data~{wl:"battery"}] if entity @s[tag=wl.ev] run return run function wl:car/battery
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:music_disc_5[minecraft:custom_data~{wl:"fuel_can"}] run return run function wl:car/fill
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:music_disc_5[minecraft:custom_data~{wl:"repair_kit"}] run return run function wl:car/fix_repair_kit
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:music_disc_otherside[minecraft:custom_data~{wl:"steel"}] run return run function wl:car/fix_steel
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] run return run function wl:car/fix_scrap
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:music_disc_5[minecraft:custom_data~{wl:"spiked_ram"}] run return run function wl:car/fit_spiked_ram
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:music_disc_5[minecraft:custom_data~{wl:"armor_plates"}] run return run function wl:car/fit_armor_plates
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:music_disc_5[minecraft:custom_data~{wl:"nitro"}] run return run function wl:car/fit_nitro
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:music_disc_5[minecraft:custom_data~{wl:"roof_gun"}] run return run function wl:car/fit_roof_gun
execute if entity @s[tag=wl.u_roof_gun] if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:music_disc_5[minecraft:custom_data~{wl:"ammo_rifle"}] run return run function wl:car/load_gun
scoreboard players set #sat wl.v 0
execute if score #sat wl.v matches 0 as @e[tag=wl.me,tag=wl.seat0,distance=..6,limit=1] run function wl:car/sit
execute if score #sat wl.v matches 0 as @e[tag=wl.me,tag=wl.seat1,distance=..6,limit=1] run function wl:car/sit
execute if score #sat wl.v matches 0 as @e[tag=wl.me,tag=wl.seat2,distance=..6,limit=1] run function wl:car/sit
execute if score #sat wl.v matches 0 as @e[tag=wl.me,tag=wl.seat3,distance=..6,limit=1] run function wl:car/sit
execute if score #sat wl.v matches 0 as @e[tag=wl.me,tag=wl.seat4,distance=..6,limit=1] run function wl:car/sit
execute if score #sat wl.v matches 0 as @e[tag=wl.me,tag=wl.seat5,distance=..6,limit=1] run function wl:car/sit
execute if score #sat wl.v matches 0 run return run title @a[tag=wl.who] actionbar {"text": "Every seat is taken", "color": "yellow"}
tag @s add wl.awake
playsound minecraft:block.iron_door.close block @a ~ ~ ~ .6 1.2
