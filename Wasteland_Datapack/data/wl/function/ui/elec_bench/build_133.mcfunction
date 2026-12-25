execute store result score #n_casing wl.v if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"steel"}]
execute unless score #n_casing wl.v matches 2.. run return 0
execute store result score #n_wires wl.v if items block ~ ~ ~ container.3 *[minecraft:custom_data~{wl:"copper_wire"}]
execute unless score #n_wires wl.v matches 6.. run return 0
execute store result score #n_extra2 wl.v if items block ~ ~ ~ container.23 *[minecraft:custom_data~{wl:"wheel"}]
execute unless score #n_extra2 wl.v matches 1.. run return 0
execute as @a[tag=wl.took,limit=1] run function wl:ui/elec_bench/give_133
execute if score #lucky wl.v matches 1 run return 0
scoreboard players set @s wl.want -1
scoreboard players remove #n_casing wl.v 2
scoreboard players operation #n wl.v = #n_casing wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.10 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:10}
scoreboard players remove #n_wires wl.v 6
scoreboard players operation #n wl.v = #n_wires wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.3 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:3}
scoreboard players remove #n_extra2 wl.v 1
scoreboard players operation #n wl.v = #n_extra2 wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.23 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:23}
