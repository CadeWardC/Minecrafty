execute store result score #n_engine wl.v if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"v8"}]
execute unless score #n_engine wl.v matches 2.. run return 0
execute store result score #n_gearbox wl.v if items block ~ ~ ~ container.11 *[minecraft:custom_data~{wl:"gearbox"}]
execute unless score #n_gearbox wl.v matches 2.. run return 0
execute store result score #n_chassis wl.v if items block ~ ~ ~ container.12 *[minecraft:custom_data~{wl:"chassis"}]
execute unless score #n_chassis wl.v matches 3.. run return 0
execute store result score #n_battery wl.v if items block ~ ~ ~ container.13 *[minecraft:custom_data~{wl:"battery"}]
execute unless score #n_battery wl.v matches 2.. run return 0
execute store result score #n_wheels wl.v if items block ~ ~ ~ container.1 *[minecraft:custom_data~{wl:"wheel"}]
execute unless score #n_wheels wl.v matches 6.. run return 0
execute store result score #n_suspension wl.v if items block ~ ~ ~ container.19 *[minecraft:custom_data~{wl:"suspension"}]
execute unless score #n_suspension wl.v matches 2.. run return 0
execute store result score #n_body wl.v if items block ~ ~ ~ container.3 *[minecraft:custom_data~{wl:"steel"}]
execute unless score #n_body wl.v matches 12.. run return 0
execute store result score #n_extra wl.v if items block ~ ~ ~ container.5 *[minecraft:custom_data~{wl:"armor_plates"}]
execute unless score #n_extra wl.v matches 1.. run return 0
execute as @a[tag=wl.took,limit=1] run function wl:ui/garage_bench/give_93
execute if score #lucky wl.v matches 1 run return 0
scoreboard players set @s wl.want -1
scoreboard players remove #n_engine wl.v 2
scoreboard players operation #n wl.v = #n_engine wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.10 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:10}
scoreboard players remove #n_gearbox wl.v 2
scoreboard players operation #n wl.v = #n_gearbox wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.11 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:11}
scoreboard players remove #n_chassis wl.v 3
scoreboard players operation #n wl.v = #n_chassis wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.12 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:12}
scoreboard players remove #n_battery wl.v 2
scoreboard players operation #n wl.v = #n_battery wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.13 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:13}
scoreboard players remove #n_wheels wl.v 6
scoreboard players operation #n wl.v = #n_wheels wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.1 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:1}
scoreboard players remove #n_suspension wl.v 2
scoreboard players operation #n wl.v = #n_suspension wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.19 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:19}
scoreboard players remove #n_body wl.v 12
scoreboard players operation #n wl.v = #n_body wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.3 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:3}
scoreboard players remove #n_extra wl.v 1
scoreboard players operation #n wl.v = #n_extra wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.5 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:5}
