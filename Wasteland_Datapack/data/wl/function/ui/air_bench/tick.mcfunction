execute unless entity @s[tag=wl.open] run function wl:ui/air_bench/open
execute if score @s wl.made matches 0.. unless items block ~ ~ ~ container.17 *[minecraft:custom_data~{uk:"made"}] run function wl:ui/air_bench/taken
execute if score @s wl.made matches ..-2 unless items block ~ ~ ~ container.17 *[minecraft:custom_data~{uk:"more"}] run function wl:ui/air_bench/taken
execute unless items block ~ ~ ~ container.26 *[minecraft:custom_data~{uk:"book"}] run function wl:ui/air_bench/book
execute if items block ~ ~ ~ container.0 * run function wl:ui/air_bench/sort {c:0}
execute if items block ~ ~ ~ container.1 * run function wl:ui/air_bench/sort {c:1}
execute if items block ~ ~ ~ container.2 * run function wl:ui/air_bench/sort {c:2}
execute if items block ~ ~ ~ container.4 * run function wl:ui/air_bench/sort {c:4}
execute if items block ~ ~ ~ container.6 * run function wl:ui/air_bench/sort {c:6}
execute if items block ~ ~ ~ container.7 * run function wl:ui/air_bench/sort {c:7}
execute if items block ~ ~ ~ container.8 * run function wl:ui/air_bench/sort {c:8}
execute if items block ~ ~ ~ container.14 * run function wl:ui/air_bench/sort {c:14}
execute if items block ~ ~ ~ container.15 * run function wl:ui/air_bench/sort {c:15}
execute if items block ~ ~ ~ container.16 * run function wl:ui/air_bench/sort {c:16}
execute if items block ~ ~ ~ container.18 * run function wl:ui/air_bench/sort {c:18}
execute if items block ~ ~ ~ container.19 * run function wl:ui/air_bench/sort {c:19}
execute if items block ~ ~ ~ container.20 * run function wl:ui/air_bench/sort {c:20}
execute if items block ~ ~ ~ container.22 * run function wl:ui/air_bench/sort {c:22}
execute if items block ~ ~ ~ container.24 * run function wl:ui/air_bench/sort {c:24}
execute if items block ~ ~ ~ container.25 * run function wl:ui/air_bench/sort {c:25}
scoreboard players set #k_blades wl.v 0
execute if items block ~ ~ ~ container.9 *[minecraft:custom_data~{wl:"propeller"}] run scoreboard players set #k_blades wl.v 1
execute if items block ~ ~ ~ container.9 *[minecraft:custom_data~{wl:"rotor"}] run scoreboard players set #k_blades wl.v 2
execute if score #k_blades wl.v matches 0 if items block ~ ~ ~ container.9 * run function wl:ui/air_bench/sort {c:9}
execute store result score #n_blades wl.v if items block ~ ~ ~ container.9 *
scoreboard players set #k_engine wl.v 0
execute if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"engine"}] run scoreboard players set #k_engine wl.v 1
execute if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"turbine"}] run scoreboard players set #k_engine wl.v 2
execute if score #k_engine wl.v matches 0 if items block ~ ~ ~ container.10 * run function wl:ui/air_bench/sort {c:10}
execute store result score #n_engine wl.v if items block ~ ~ ~ container.10 *
scoreboard players set #k_controls wl.v 0
execute if items block ~ ~ ~ container.11 *[minecraft:custom_data~{wl:"control_panel"}] run scoreboard players set #k_controls wl.v 1
execute if score #k_controls wl.v matches 0 if items block ~ ~ ~ container.11 * run function wl:ui/air_bench/sort {c:11}
execute store result score #n_controls wl.v if items block ~ ~ ~ container.11 *
scoreboard players set #k_frame wl.v 0
execute if items block ~ ~ ~ container.12 *[minecraft:custom_data~{wl:"chassis"}] run scoreboard players set #k_frame wl.v 1
execute if score #k_frame wl.v matches 0 if items block ~ ~ ~ container.12 * run function wl:ui/air_bench/sort {c:12}
execute store result score #n_frame wl.v if items block ~ ~ ~ container.12 *
scoreboard players set #k_wings wl.v 0
execute if items block ~ ~ ~ container.3 *[minecraft:custom_data~{wl:"wing"}] run scoreboard players set #k_wings wl.v 1
execute if score #k_wings wl.v matches 0 if items block ~ ~ ~ container.3 * run function wl:ui/air_bench/sort {c:3}
execute store result score #n_wings wl.v if items block ~ ~ ~ container.3 *
scoreboard players set #k_gear wl.v 0
execute if items block ~ ~ ~ container.21 *[minecraft:custom_data~{wl:"landing_gear"}] run scoreboard players set #k_gear wl.v 1
execute if score #k_gear wl.v matches 0 if items block ~ ~ ~ container.21 * run function wl:ui/air_bench/sort {c:21}
execute store result score #n_gear wl.v if items block ~ ~ ~ container.21 *
scoreboard players set #k_battery wl.v 0
execute if items block ~ ~ ~ container.13 *[minecraft:custom_data~{wl:"battery"}] run scoreboard players set #k_battery wl.v 1
execute if score #k_battery wl.v matches 0 if items block ~ ~ ~ container.13 * run function wl:ui/air_bench/sort {c:13}
execute store result score #n_battery wl.v if items block ~ ~ ~ container.13 *
scoreboard players set #k_body wl.v 0
execute if items block ~ ~ ~ container.5 *[minecraft:custom_data~{wl:"steel"}] run scoreboard players set #k_body wl.v 1
execute if score #k_body wl.v matches 0 if items block ~ ~ ~ container.5 * run function wl:ui/air_bench/sort {c:5}
execute store result score #n_body wl.v if items block ~ ~ ~ container.5 *
scoreboard players set #k_extra wl.v 0
execute if items block ~ ~ ~ container.23 *[minecraft:custom_data~{wl:"titanium"}] run scoreboard players set #k_extra wl.v 1
execute if score #k_extra wl.v matches 0 if items block ~ ~ ~ container.23 * run function wl:ui/air_bench/sort {c:23}
execute store result score #n_extra wl.v if items block ~ ~ ~ container.23 *
scoreboard players set #r wl.v -1
execute if score @s wl.want matches 0.. run scoreboard players set #r wl.v -2
execute if score @s wl.want matches 0.. run scoreboard players operation #r wl.v -= @s wl.want
execute if score #k_blades wl.v matches 1 if score #k_engine wl.v matches 1 if score #k_controls wl.v matches 1 if score #k_frame wl.v matches 1 if score #k_wings wl.v matches 1 if score #k_gear wl.v matches 1 if score #k_battery wl.v matches 1 if score #k_body wl.v matches 0 if score #k_extra wl.v matches 0 run function wl:ui/air_bench/fits_101
execute if score #k_blades wl.v matches 2 if score #k_engine wl.v matches 2 if score #k_controls wl.v matches 1 if score #k_frame wl.v matches 1 if score #k_wings wl.v matches 0 if score #k_gear wl.v matches 0 if score #k_battery wl.v matches 1 if score #k_body wl.v matches 1 if score #k_extra wl.v matches 0 run function wl:ui/air_bench/fits_102
execute if score #k_blades wl.v matches 1 if score #k_engine wl.v matches 1 if score #k_controls wl.v matches 1 if score #k_frame wl.v matches 1 if score #k_wings wl.v matches 1 if score #k_gear wl.v matches 1 if score #k_battery wl.v matches 1 if score #k_body wl.v matches 1 if score #k_extra wl.v matches 1 run function wl:ui/air_bench/fits_103
execute if score #k_blades wl.v matches 2 if score #k_engine wl.v matches 2 if score #k_controls wl.v matches 1 if score #k_frame wl.v matches 1 if score #k_wings wl.v matches 0 if score #k_gear wl.v matches 0 if score #k_battery wl.v matches 1 if score #k_body wl.v matches 1 if score #k_extra wl.v matches 1 run function wl:ui/air_bench/fits_104
execute unless items block ~ ~ ~ container.17 * run scoreboard players set @s wl.made -1
execute if score @s wl.made matches -1 if items block ~ ~ ~ container.17 * run function wl:ui/air_bench/sort {c:17}
execute unless score @s wl.made = #r wl.v run function wl:ui/air_bench/show
