scoreboard players set @e[type=interaction,tag=wl.bench,distance=..1,limit=1,sort=nearest] wl.want 100
execute if items block ~ ~ ~ container.9 * unless items block ~ ~ ~ container.9 *[minecraft:custom_data~{wl:"propeller"}] run function wl:ui/back {c:9}
execute store result score #m wl.v if items block ~ ~ ~ container.9 *
execute if score #m wl.v matches ..1 run function wl:ui/air_bench/add_100_blades
execute if items block ~ ~ ~ container.10 * unless items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"engine"}] run function wl:ui/back {c:10}
execute store result score #m wl.v if items block ~ ~ ~ container.10 *
execute if score #m wl.v matches ..1 run function wl:ui/air_bench/add_100_engine
execute if items block ~ ~ ~ container.11 * unless items block ~ ~ ~ container.11 *[minecraft:custom_data~{wl:"control_panel"}] run function wl:ui/back {c:11}
execute store result score #m wl.v if items block ~ ~ ~ container.11 *
execute if score #m wl.v matches ..0 run function wl:ui/air_bench/add_100_controls
execute if items block ~ ~ ~ container.12 * unless items block ~ ~ ~ container.12 *[minecraft:custom_data~{wl:"chassis"}] run function wl:ui/back {c:12}
execute store result score #m wl.v if items block ~ ~ ~ container.12 *
execute if score #m wl.v matches ..2 run function wl:ui/air_bench/add_100_frame
execute if items block ~ ~ ~ container.3 * unless items block ~ ~ ~ container.3 *[minecraft:custom_data~{wl:"wing"}] run function wl:ui/back {c:3}
execute store result score #m wl.v if items block ~ ~ ~ container.3 *
execute if score #m wl.v matches ..3 run function wl:ui/air_bench/add_100_wings
execute if items block ~ ~ ~ container.21 * unless items block ~ ~ ~ container.21 *[minecraft:custom_data~{wl:"landing_gear"}] run function wl:ui/back {c:21}
execute store result score #m wl.v if items block ~ ~ ~ container.21 *
execute if score #m wl.v matches ..1 run function wl:ui/air_bench/add_100_gear
execute if items block ~ ~ ~ container.13 * unless items block ~ ~ ~ container.13 *[minecraft:custom_data~{wl:"battery"}] run function wl:ui/back {c:13}
execute store result score #m wl.v if items block ~ ~ ~ container.13 *
execute if score #m wl.v matches ..1 run function wl:ui/air_bench/add_100_battery
execute if items block ~ ~ ~ container.5 * unless items block ~ ~ ~ container.5 *[minecraft:custom_data~{wl:"steel"}] run function wl:ui/back {c:5}
execute store result score #m wl.v if items block ~ ~ ~ container.5 *
execute if score #m wl.v matches ..5 run function wl:ui/air_bench/add_100_body
execute if items block ~ ~ ~ container.23 * unless items block ~ ~ ~ container.23 *[minecraft:custom_data~{wl:"titanium"}] run function wl:ui/back {c:23}
execute store result score #m wl.v if items block ~ ~ ~ container.23 *
execute if score #m wl.v matches ..7 run function wl:ui/air_bench/add_100_extra
