scoreboard players set @e[type=interaction,tag=wl.bench,distance=..1,limit=1,sort=nearest] wl.want 122
execute if items block ~ ~ ~ container.10 * unless items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"steel"}] run function wl:ui/back {c:10}
execute store result score #m wl.v if items block ~ ~ ~ container.10 *
execute if score #m wl.v matches ..11 run function wl:ui/elec_bench/add_122_casing
execute if items block ~ ~ ~ container.3 * run function wl:ui/back {c:3}
execute if items block ~ ~ ~ container.12 * unless items block ~ ~ ~ container.12 *[minecraft:custom_data~{wl:"circuit"}] run function wl:ui/back {c:12}
execute store result score #m wl.v if items block ~ ~ ~ container.12 *
execute if score #m wl.v matches ..0 run function wl:ui/elec_bench/add_122_circuit
execute if items block ~ ~ ~ container.21 * unless items block ~ ~ ~ container.21 *[minecraft:custom_data~{wl:"transformer"}] run function wl:ui/back {c:21}
execute store result score #m wl.v if items block ~ ~ ~ container.21 *
execute if score #m wl.v matches ..0 run function wl:ui/elec_bench/add_122_power
execute if items block ~ ~ ~ container.14 * unless items block ~ ~ ~ container.14 *[minecraft:custom_data~{wl:"motor"}] run function wl:ui/back {c:14}
execute store result score #m wl.v if items block ~ ~ ~ container.14 *
execute if score #m wl.v matches ..0 run function wl:ui/elec_bench/add_122_motor
execute if items block ~ ~ ~ container.1 * unless items block ~ ~ ~ container.1 minecraft:glass run function wl:ui/back {c:1}
execute store result score #m wl.v if items block ~ ~ ~ container.1 *
execute if score #m wl.v matches ..1 run function wl:ui/elec_bench/add_122_extra
execute if items block ~ ~ ~ container.23 * run function wl:ui/back {c:23}
