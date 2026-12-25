scoreboard players set @e[type=interaction,tag=wl.bench,distance=..1,limit=1,sort=nearest] wl.want 100
execute if items block ~ ~ ~ container.10 * run function wl:ui/back {c:10}
execute if items block ~ ~ ~ container.11 * run function wl:ui/back {c:11}
execute if items block ~ ~ ~ container.12 * run function wl:ui/back {c:12}
execute if items block ~ ~ ~ container.13 * run function wl:ui/back {c:13}
execute if items block ~ ~ ~ container.1 * run function wl:ui/back {c:1}
execute if items block ~ ~ ~ container.19 * run function wl:ui/back {c:19}
execute if items block ~ ~ ~ container.3 * unless items block ~ ~ ~ container.3 *[minecraft:custom_data~{wl:"steel"}] run function wl:ui/back {c:3}
execute store result score #m wl.v if items block ~ ~ ~ container.3 *
execute if score #m wl.v matches ..5 run function wl:ui/garage_bench/add_100_body
execute if items block ~ ~ ~ container.5 * unless items block ~ ~ ~ container.5 *[minecraft:custom_data~{wl:"turret"}] run function wl:ui/back {c:5}
execute store result score #m wl.v if items block ~ ~ ~ container.5 *
execute if score #m wl.v matches ..0 run function wl:ui/garage_bench/add_100_extra
execute if items block ~ ~ ~ container.23 * unless items block ~ ~ ~ container.23 *[minecraft:custom_data~{wl:"circuit"}] run function wl:ui/back {c:23}
execute store result score #m wl.v if items block ~ ~ ~ container.23 *
execute if score #m wl.v matches ..0 run function wl:ui/garage_bench/add_100_extra2
