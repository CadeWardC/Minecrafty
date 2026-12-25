execute store result score #n_wires wl.v if items block ~ ~ ~ container.3 *[minecraft:custom_data~{wl:"copper_wire"}]
execute unless score #n_wires wl.v matches 3.. run return 0
execute store result score #n_extra wl.v if items block ~ ~ ~ container.1 *[minecraft:custom_data~{wl:"rubber"}]
execute unless score #n_extra wl.v matches 1.. run return 0
execute as @a[tag=wl.took,limit=1] run function wl:ui/elec_bench/give_105

scoreboard players set @s wl.want -1
scoreboard players remove #n_wires wl.v 3
scoreboard players operation #n wl.v = #n_wires wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.3 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:3}
scoreboard players remove #n_extra wl.v 1
scoreboard players operation #n wl.v = #n_extra wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.1 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:1}
