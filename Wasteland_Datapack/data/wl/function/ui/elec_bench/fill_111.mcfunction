scoreboard players set @e[type=interaction,tag=wl.bench,distance=..1,limit=1,sort=nearest] wl.want 111
execute if items block ~ ~ ~ container.10 * unless items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"steel"}] run function wl:ui/back {c:10}
execute store result score #m wl.v if items block ~ ~ ~ container.10 *
execute if score #m wl.v matches ..19 run function wl:ui/elec_bench/add_111_casing
execute if items block ~ ~ ~ container.3 * run function wl:ui/back {c:3}
execute if items block ~ ~ ~ container.12 * unless items block ~ ~ ~ container.12 *[minecraft:custom_data~{wl:"control_panel"}] run function wl:ui/back {c:12}
execute store result score #m wl.v if items block ~ ~ ~ container.12 *
execute if score #m wl.v matches ..0 run function wl:ui/elec_bench/add_111_circuit
execute if items block ~ ~ ~ container.21 * unless items block ~ ~ ~ container.21 *[minecraft:custom_data~{wl:"transformer"}] run function wl:ui/back {c:21}
execute store result score #m wl.v if items block ~ ~ ~ container.21 *
execute if score #m wl.v matches ..2 run function wl:ui/elec_bench/add_111_power
execute if items block ~ ~ ~ container.14 * unless items block ~ ~ ~ container.14 *[minecraft:custom_data~{wl:"motor"}] run function wl:ui/back {c:14}
execute store result score #m wl.v if items block ~ ~ ~ container.14 *
execute if score #m wl.v matches ..0 run function wl:ui/elec_bench/add_111_motor
execute if items block ~ ~ ~ container.1 * unless items block ~ ~ ~ container.1 *[minecraft:custom_data~{wl:"titanium"}] run function wl:ui/back {c:1}
execute store result score #m wl.v if items block ~ ~ ~ container.1 *
execute if score #m wl.v matches ..5 run function wl:ui/elec_bench/add_111_extra
execute if items block ~ ~ ~ container.23 * run function wl:ui/back {c:23}
