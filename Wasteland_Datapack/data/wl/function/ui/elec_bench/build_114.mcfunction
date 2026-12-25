execute store result score #n_casing wl.v if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"steel"}]
execute unless score #n_casing wl.v matches 20.. run return 0
execute store result score #n_circuit wl.v if items block ~ ~ ~ container.12 *[minecraft:custom_data~{wl:"control_panel"}]
execute unless score #n_circuit wl.v matches 1.. run return 0
execute store result score #n_power wl.v if items block ~ ~ ~ container.21 *[minecraft:custom_data~{wl:"transformer"}]
execute unless score #n_power wl.v matches 3.. run return 0
execute store result score #n_motor wl.v if items block ~ ~ ~ container.14 *[minecraft:custom_data~{wl:"motor"}]
execute unless score #n_motor wl.v matches 1.. run return 0
execute store result score #n_extra wl.v if items block ~ ~ ~ container.1 *[minecraft:custom_data~{wl:"titanium"}]
execute unless score #n_extra wl.v matches 6.. run return 0
execute as @a[tag=wl.took,limit=1] run function wl:ui/elec_bench/give_114

scoreboard players set @s wl.want -1
scoreboard players remove #n_casing wl.v 20
scoreboard players operation #n wl.v = #n_casing wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.10 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:10}
scoreboard players remove #n_circuit wl.v 1
scoreboard players operation #n wl.v = #n_circuit wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.12 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:12}
scoreboard players remove #n_power wl.v 3
scoreboard players operation #n wl.v = #n_power wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.21 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:21}
scoreboard players remove #n_motor wl.v 1
scoreboard players operation #n wl.v = #n_motor wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.14 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:14}
scoreboard players remove #n_extra wl.v 6
scoreboard players operation #n wl.v = #n_extra wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.1 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:1}
