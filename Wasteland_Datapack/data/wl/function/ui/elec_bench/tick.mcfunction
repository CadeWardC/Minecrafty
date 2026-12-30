execute unless entity @s[tag=wl.open] run function wl:ui/elec_bench/open
execute if score @s wl.made matches 0.. unless items block ~ ~ ~ container.17 *[minecraft:custom_data~{uk:"made"}] run function wl:ui/elec_bench/taken
execute if score @s wl.made matches ..-2 unless items block ~ ~ ~ container.17 *[minecraft:custom_data~{uk:"more"}] run function wl:ui/elec_bench/taken
execute unless items block ~ ~ ~ container.26 *[minecraft:custom_data~{uk:"book"}] run function wl:ui/elec_bench/book
execute if items block ~ ~ ~ container.0 * run function wl:ui/elec_bench/sort {c:0}
execute if items block ~ ~ ~ container.2 * run function wl:ui/elec_bench/sort {c:2}
execute if items block ~ ~ ~ container.4 * run function wl:ui/elec_bench/sort {c:4}
execute if items block ~ ~ ~ container.5 * run function wl:ui/elec_bench/sort {c:5}
execute if items block ~ ~ ~ container.6 * run function wl:ui/elec_bench/sort {c:6}
execute if items block ~ ~ ~ container.7 * run function wl:ui/elec_bench/sort {c:7}
execute if items block ~ ~ ~ container.8 * run function wl:ui/elec_bench/sort {c:8}
execute if items block ~ ~ ~ container.9 * run function wl:ui/elec_bench/sort {c:9}
execute if items block ~ ~ ~ container.11 * run function wl:ui/elec_bench/sort {c:11}
execute if items block ~ ~ ~ container.13 * run function wl:ui/elec_bench/sort {c:13}
execute if items block ~ ~ ~ container.15 * run function wl:ui/elec_bench/sort {c:15}
execute if items block ~ ~ ~ container.16 * run function wl:ui/elec_bench/sort {c:16}
execute if items block ~ ~ ~ container.18 * run function wl:ui/elec_bench/sort {c:18}
execute if items block ~ ~ ~ container.19 * run function wl:ui/elec_bench/sort {c:19}
execute if items block ~ ~ ~ container.20 * run function wl:ui/elec_bench/sort {c:20}
execute if items block ~ ~ ~ container.22 * run function wl:ui/elec_bench/sort {c:22}
execute if items block ~ ~ ~ container.24 * run function wl:ui/elec_bench/sort {c:24}
execute if items block ~ ~ ~ container.25 * run function wl:ui/elec_bench/sort {c:25}
scoreboard players set #k_casing wl.v 0
execute if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"steel"}] run scoreboard players set #k_casing wl.v 1
execute if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"plastic"}] run scoreboard players set #k_casing wl.v 2
execute if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"sorter"}] run scoreboard players set #k_casing wl.v 3
execute if score #k_casing wl.v matches 0 if items block ~ ~ ~ container.10 * run function wl:ui/elec_bench/sort {c:10}
execute store result score #n_casing wl.v if items block ~ ~ ~ container.10 *
scoreboard players set #k_wires wl.v 0
execute if items block ~ ~ ~ container.3 *[minecraft:custom_data~{wl:"copper_wire"}] run scoreboard players set #k_wires wl.v 1
execute if score #k_wires wl.v matches 0 if items block ~ ~ ~ container.3 * run function wl:ui/elec_bench/sort {c:3}
execute store result score #n_wires wl.v if items block ~ ~ ~ container.3 *
scoreboard players set #k_circuit wl.v 0
execute if items block ~ ~ ~ container.12 *[minecraft:custom_data~{wl:"circuit"}] run scoreboard players set #k_circuit wl.v 1
execute if items block ~ ~ ~ container.12 *[minecraft:custom_data~{wl:"control_panel"}] run scoreboard players set #k_circuit wl.v 2
execute if score #k_circuit wl.v matches 0 if items block ~ ~ ~ container.12 * run function wl:ui/elec_bench/sort {c:12}
execute store result score #n_circuit wl.v if items block ~ ~ ~ container.12 *
scoreboard players set #k_power wl.v 0
execute if items block ~ ~ ~ container.21 *[minecraft:custom_data~{wl:"battery"}] run scoreboard players set #k_power wl.v 1
execute if items block ~ ~ ~ container.21 *[minecraft:custom_data~{wl:"transformer"}] run scoreboard players set #k_power wl.v 2
execute if score #k_power wl.v matches 0 if items block ~ ~ ~ container.21 * run function wl:ui/elec_bench/sort {c:21}
execute store result score #n_power wl.v if items block ~ ~ ~ container.21 *
scoreboard players set #k_motor wl.v 0
execute if items block ~ ~ ~ container.14 *[minecraft:custom_data~{wl:"motor"}] run scoreboard players set #k_motor wl.v 1
execute if items block ~ ~ ~ container.14 *[minecraft:custom_data~{wl:"engine"}] run scoreboard players set #k_motor wl.v 2
execute if score #k_motor wl.v matches 0 if items block ~ ~ ~ container.14 * run function wl:ui/elec_bench/sort {c:14}
execute store result score #n_motor wl.v if items block ~ ~ ~ container.14 *
scoreboard players set #k_extra wl.v 0
execute if items block ~ ~ ~ container.1 minecraft:glass run scoreboard players set #k_extra wl.v 1
execute if items block ~ ~ ~ container.1 *[minecraft:custom_data~{wl:"rubber"}] run scoreboard players set #k_extra wl.v 2
execute if items block ~ ~ ~ container.1 minecraft:redstone run scoreboard players set #k_extra wl.v 3
execute if items block ~ ~ ~ container.1 *[minecraft:custom_data~{wl:"scrap"}] run scoreboard players set #k_extra wl.v 4
execute if items block ~ ~ ~ container.1 *[minecraft:custom_data~{wl:"titanium"}] run scoreboard players set #k_extra wl.v 5
execute if items block ~ ~ ~ container.1 minecraft:stick run scoreboard players set #k_extra wl.v 6
execute if items block ~ ~ ~ container.1 *[minecraft:custom_data~{wl:"acid"}] run scoreboard players set #k_extra wl.v 7
execute if items block ~ ~ ~ container.1 minecraft:gunpowder run scoreboard players set #k_extra wl.v 8
execute if items block ~ ~ ~ container.1 *[minecraft:custom_data~{wl:"medkit"}] run scoreboard players set #k_extra wl.v 9
execute if score #k_extra wl.v matches 0 if items block ~ ~ ~ container.1 * run function wl:ui/elec_bench/sort {c:1}
execute store result score #n_extra wl.v if items block ~ ~ ~ container.1 *
scoreboard players set #k_extra2 wl.v 0
execute if items block ~ ~ ~ container.23 *[minecraft:custom_data~{wl:"wheel"}] run scoreboard players set #k_extra2 wl.v 1
execute if items block ~ ~ ~ container.23 *[minecraft:custom_data~{wl:"lens"}] run scoreboard players set #k_extra2 wl.v 2
execute if items block ~ ~ ~ container.23 *[minecraft:custom_data~{wl:"rope"}] run scoreboard players set #k_extra2 wl.v 3
execute if items block ~ ~ ~ container.23 *[minecraft:custom_data~{wl:"silicon"}] run scoreboard players set #k_extra2 wl.v 4
execute if score #k_extra2 wl.v matches 0 if items block ~ ~ ~ container.23 * run function wl:ui/elec_bench/sort {c:23}
execute store result score #n_extra2 wl.v if items block ~ ~ ~ container.23 *
scoreboard players set #r wl.v -1
execute if score @s wl.want matches 0.. run scoreboard players set #r wl.v -2
execute if score @s wl.want matches 0.. run scoreboard players operation #r wl.v -= @s wl.want
execute if score #k_casing wl.v matches 0 if score #k_wires wl.v matches 1 if score #k_circuit wl.v matches 0 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 2 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_107
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 1 if score #k_circuit wl.v matches 0 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 2 if score #k_extra wl.v matches 2 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_108
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 0 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 1 if score #k_extra2 wl.v matches 4 run function wl:ui/elec_bench/fits_109
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 1 if score #k_circuit wl.v matches 0 if score #k_power wl.v matches 1 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 7 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_110
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 1 if score #k_circuit wl.v matches 0 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 6 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_111
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 1 if score #k_circuit wl.v matches 0 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 3 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_112
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 1 if score #k_circuit wl.v matches 0 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 1 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_113
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 0 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 1 if score #k_extra2 wl.v matches 2 run function wl:ui/elec_bench/fits_114
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 1 if score #k_circuit wl.v matches 0 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 2 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_115
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 0 if score #k_circuit wl.v matches 2 if score #k_power wl.v matches 2 if score #k_motor wl.v matches 1 if score #k_extra wl.v matches 5 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_116
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 0 if score #k_circuit wl.v matches 0 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 1 if score #k_extra wl.v matches 2 if score #k_extra2 wl.v matches 1 run function wl:ui/elec_bench/fits_117
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 1 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 0 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_118
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 0 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 1 if score #k_extra wl.v matches 0 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_119
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 1 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 1 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 3 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_120
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 0 if score #k_circuit wl.v matches 0 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 1 if score #k_extra wl.v matches 2 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_121
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 0 if score #k_circuit wl.v matches 0 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 1 if score #k_extra wl.v matches 0 if score #k_extra2 wl.v matches 3 run function wl:ui/elec_bench/fits_122
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 1 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 1 if score #k_extra wl.v matches 0 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_123
execute if score #k_casing wl.v matches 3 if score #k_wires wl.v matches 1 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 0 if score #k_extra2 wl.v matches 2 run function wl:ui/elec_bench/fits_124
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 1 if score #k_circuit wl.v matches 0 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 1 if score #k_extra wl.v matches 0 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_125
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 1 if score #k_circuit wl.v matches 0 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 0 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_126
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 1 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 3 if score #k_extra2 wl.v matches 2 run function wl:ui/elec_bench/fits_127
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 0 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 1 if score #k_extra wl.v matches 4 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_128
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 0 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 1 if score #k_extra wl.v matches 2 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_129
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 0 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 1 if score #k_extra wl.v matches 0 if score #k_extra2 wl.v matches 1 run function wl:ui/elec_bench/fits_130
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 0 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 2 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 2 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_131
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 0 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 2 if score #k_motor wl.v matches 1 if score #k_extra wl.v matches 1 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_132
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 0 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 2 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 1 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_133
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 1 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 1 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 0 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_134
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 1 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 0 if score #k_extra2 wl.v matches 2 run function wl:ui/elec_bench/fits_135
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 0 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 1 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_136
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 0 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 2 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 9 if score #k_extra2 wl.v matches 0 run function wl:ui/elec_bench/fits_137
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 0 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 1 if score #k_motor wl.v matches 1 if score #k_extra wl.v matches 8 if score #k_extra2 wl.v matches 1 run function wl:ui/elec_bench/fits_138
execute if score #k_casing wl.v matches 2 if score #k_wires wl.v matches 0 if score #k_circuit wl.v matches 1 if score #k_power wl.v matches 1 if score #k_motor wl.v matches 1 if score #k_extra wl.v matches 5 if score #k_extra2 wl.v matches 2 run function wl:ui/elec_bench/fits_139
execute if score #k_casing wl.v matches 1 if score #k_wires wl.v matches 1 if score #k_circuit wl.v matches 0 if score #k_power wl.v matches 0 if score #k_motor wl.v matches 0 if score #k_extra wl.v matches 0 if score #k_extra2 wl.v matches 1 run function wl:ui/elec_bench/fits_140
execute unless items block ~ ~ ~ container.17 * run scoreboard players set @s wl.made -1
execute if score @s wl.made matches -1 if items block ~ ~ ~ container.17 * run function wl:ui/elec_bench/sort {c:17}
execute unless score @s wl.made = #r wl.v run function wl:ui/elec_bench/show
