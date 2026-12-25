execute store result score #n_casing wl.v if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"plastic"}]
execute unless score #n_casing wl.v matches 6.. run return 0
execute store result score #n_circuit wl.v if items block ~ ~ ~ container.12 *[minecraft:custom_data~{wl:"circuit"}]
execute unless score #n_circuit wl.v matches 2.. run return 0
execute store result score #n_power wl.v if items block ~ ~ ~ container.21 *[minecraft:custom_data~{wl:"battery"}]
execute unless score #n_power wl.v matches 1.. run return 0
execute store result score #n_motor wl.v if items block ~ ~ ~ container.14 *[minecraft:custom_data~{wl:"motor"}]
execute unless score #n_motor wl.v matches 2.. run return 0
execute store result score #n_extra wl.v if items block ~ ~ ~ container.1 *[minecraft:custom_data~{wl:"titanium"}]
execute unless score #n_extra wl.v matches 2.. run return 0
execute store result score #n_extra2 wl.v if items block ~ ~ ~ container.23 *[minecraft:custom_data~{wl:"lens"}]
execute unless score #n_extra2 wl.v matches 1.. run return 0
execute as @a[tag=wl.took,limit=1] run function wl:ui/elec_bench/give_132
execute if score #lucky wl.v matches 1 run return 0
scoreboard players set @s wl.want -1
scoreboard players remove #n_casing wl.v 6
scoreboard players operation #n wl.v = #n_casing wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.10 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:10}
scoreboard players remove #n_circuit wl.v 2
scoreboard players operation #n wl.v = #n_circuit wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.12 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:12}
scoreboard players remove #n_power wl.v 1
scoreboard players operation #n wl.v = #n_power wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.21 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:21}
scoreboard players remove #n_motor wl.v 2
scoreboard players operation #n wl.v = #n_motor wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.14 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:14}
scoreboard players remove #n_extra wl.v 2
scoreboard players operation #n wl.v = #n_extra wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.1 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:1}
scoreboard players remove #n_extra2 wl.v 1
scoreboard players operation #n wl.v = #n_extra2 wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.23 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:23}
