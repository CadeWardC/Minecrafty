execute store result score #n_casing wl.v if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"steel"}]
execute unless score #n_casing wl.v matches 3.. run return 0
execute store result score #n_wires wl.v if items block ~ ~ ~ container.3 *[minecraft:custom_data~{wl:"copper_wire"}]
execute unless score #n_wires wl.v matches 4.. run return 0
execute store result score #n_circuit wl.v if items block ~ ~ ~ container.12 *[minecraft:custom_data~{wl:"circuit"}]
execute unless score #n_circuit wl.v matches 2.. run return 0
execute store result score #n_power wl.v if items block ~ ~ ~ container.21 *[minecraft:custom_data~{wl:"battery"}]
execute unless score #n_power wl.v matches 1.. run return 0
execute as @a[tag=wl.took,limit=1] run function wl:ui/elec_bench/give_124

scoreboard players set @s wl.want -1
scoreboard players remove #n_casing wl.v 3
scoreboard players operation #n wl.v = #n_casing wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.10 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:10}
scoreboard players remove #n_wires wl.v 4
scoreboard players operation #n wl.v = #n_wires wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.3 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:3}
scoreboard players remove #n_circuit wl.v 2
scoreboard players operation #n wl.v = #n_circuit wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.12 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:12}
scoreboard players remove #n_power wl.v 1
scoreboard players operation #n wl.v = #n_power wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.21 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:21}
