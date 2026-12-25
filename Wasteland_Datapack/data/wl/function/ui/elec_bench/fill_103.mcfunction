scoreboard players set @e[type=interaction,tag=wl.bench,distance=..1,limit=1,sort=nearest] wl.want 103
execute if items block ~ ~ ~ container.10 * unless items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"steel"}] run function wl:ui/back {c:10}
execute store result score #m wl.v if items block ~ ~ ~ container.10 *
execute if score #m wl.v matches ..5 run function wl:ui/elec_bench/add_103_casing
execute if items block ~ ~ ~ container.3 * unless items block ~ ~ ~ container.3 *[minecraft:custom_data~{wl:"copper_wire"}] run function wl:ui/back {c:3}
execute store result score #m wl.v if items block ~ ~ ~ container.3 *
execute if score #m wl.v matches ..5 run function wl:ui/elec_bench/add_103_wires
execute if items block ~ ~ ~ container.12 * run function wl:ui/back {c:12}
execute if items block ~ ~ ~ container.21 * run function wl:ui/back {c:21}
execute if items block ~ ~ ~ container.14 * unless items block ~ ~ ~ container.14 *[minecraft:custom_data~{wl:"engine"}] run function wl:ui/back {c:14}
execute store result score #m wl.v if items block ~ ~ ~ container.14 *
execute if score #m wl.v matches ..0 run function wl:ui/elec_bench/add_103_motor
execute if items block ~ ~ ~ container.1 * unless items block ~ ~ ~ container.1 *[minecraft:custom_data~{wl:"rubber"}] run function wl:ui/back {c:1}
execute store result score #m wl.v if items block ~ ~ ~ container.1 *
execute if score #m wl.v matches ..1 run function wl:ui/elec_bench/add_103_extra
execute if items block ~ ~ ~ container.23 * run function wl:ui/back {c:23}
