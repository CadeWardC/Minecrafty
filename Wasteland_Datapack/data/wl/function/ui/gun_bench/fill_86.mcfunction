scoreboard players set @e[type=interaction,tag=wl.bench,distance=..1,limit=1,sort=nearest] wl.want 86
execute if items block ~ ~ ~ container.9 * unless items block ~ ~ ~ container.9 *[minecraft:custom_data~{wl:"rifled_barrel"}] run function wl:ui/back {c:9}
execute store result score #m wl.v if items block ~ ~ ~ container.9 *
execute if score #m wl.v matches ..1 run function wl:ui/gun_bench/add_86_barrel
execute if items block ~ ~ ~ container.2 * unless items block ~ ~ ~ container.2 *[minecraft:custom_data~{wl:"bolt"}] run function wl:ui/back {c:2}
execute store result score #m wl.v if items block ~ ~ ~ container.2 *
execute if score #m wl.v matches ..0 run function wl:ui/gun_bench/add_86_bolt
execute if items block ~ ~ ~ container.11 * unless items block ~ ~ ~ container.11 *[minecraft:custom_data~{wl:"receiver"}] run function wl:ui/back {c:11}
execute store result score #m wl.v if items block ~ ~ ~ container.11 *
execute if score #m wl.v matches ..0 run function wl:ui/gun_bench/add_86_receiver
execute if items block ~ ~ ~ container.20 * unless items block ~ ~ ~ container.20 *[minecraft:custom_data~{wl:"magazine"}] run function wl:ui/back {c:20}
execute store result score #m wl.v if items block ~ ~ ~ container.20 *
execute if score #m wl.v matches ..0 run function wl:ui/gun_bench/add_86_magazine
execute if items block ~ ~ ~ container.22 * unless items block ~ ~ ~ container.22 *[minecraft:custom_data~{wl:"trigger"}] run function wl:ui/back {c:22}
execute store result score #m wl.v if items block ~ ~ ~ container.22 *
execute if score #m wl.v matches ..0 run function wl:ui/gun_bench/add_86_trigger
execute if items block ~ ~ ~ container.14 * unless items block ~ ~ ~ container.14 *[minecraft:custom_data~{wl:"stock"}] run function wl:ui/back {c:14}
execute store result score #m wl.v if items block ~ ~ ~ container.14 *
execute if score #m wl.v matches ..0 run function wl:ui/gun_bench/add_86_stock
execute if items block ~ ~ ~ container.4 * unless items block ~ ~ ~ container.4 *[minecraft:custom_data~{wl:"steel"}] run function wl:ui/back {c:4}
execute store result score #m wl.v if items block ~ ~ ~ container.4 *
execute if score #m wl.v matches ..1 run function wl:ui/gun_bench/add_86_extra
