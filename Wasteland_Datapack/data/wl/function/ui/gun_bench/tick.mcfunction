execute unless entity @s[tag=wl.open] run function wl:ui/gun_bench/open
execute if score @s wl.made matches 0.. unless items block ~ ~ ~ container.17 *[minecraft:custom_data~{uk:"made"}] run function wl:ui/gun_bench/taken
execute if score @s wl.made matches ..-2 unless items block ~ ~ ~ container.17 *[minecraft:custom_data~{uk:"more"}] run function wl:ui/gun_bench/taken
execute unless items block ~ ~ ~ container.26 *[minecraft:custom_data~{uk:"book"}] run function wl:ui/gun_bench/book
execute if items block ~ ~ ~ container.0 * run function wl:ui/gun_bench/sort {c:0}
execute if items block ~ ~ ~ container.1 * run function wl:ui/gun_bench/sort {c:1}
execute if items block ~ ~ ~ container.3 * run function wl:ui/gun_bench/sort {c:3}
execute if items block ~ ~ ~ container.5 * run function wl:ui/gun_bench/sort {c:5}
execute if items block ~ ~ ~ container.6 * run function wl:ui/gun_bench/sort {c:6}
execute if items block ~ ~ ~ container.7 * run function wl:ui/gun_bench/sort {c:7}
execute if items block ~ ~ ~ container.8 * run function wl:ui/gun_bench/sort {c:8}
execute if items block ~ ~ ~ container.10 * run function wl:ui/gun_bench/sort {c:10}
execute if items block ~ ~ ~ container.12 * run function wl:ui/gun_bench/sort {c:12}
execute if items block ~ ~ ~ container.13 * run function wl:ui/gun_bench/sort {c:13}
execute if items block ~ ~ ~ container.15 * run function wl:ui/gun_bench/sort {c:15}
execute if items block ~ ~ ~ container.16 * run function wl:ui/gun_bench/sort {c:16}
execute if items block ~ ~ ~ container.18 * run function wl:ui/gun_bench/sort {c:18}
execute if items block ~ ~ ~ container.19 * run function wl:ui/gun_bench/sort {c:19}
execute if items block ~ ~ ~ container.21 * run function wl:ui/gun_bench/sort {c:21}
execute if items block ~ ~ ~ container.23 * run function wl:ui/gun_bench/sort {c:23}
execute if items block ~ ~ ~ container.24 * run function wl:ui/gun_bench/sort {c:24}
execute if items block ~ ~ ~ container.25 * run function wl:ui/gun_bench/sort {c:25}
scoreboard players set #k_barrel wl.v 0
execute if items block ~ ~ ~ container.9 *[minecraft:custom_data~{wl:"barrel"}] run scoreboard players set #k_barrel wl.v 1
execute if items block ~ ~ ~ container.9 *[minecraft:custom_data~{wl:"rifled_barrel"}] run scoreboard players set #k_barrel wl.v 2
execute if score #k_barrel wl.v matches 0 if items block ~ ~ ~ container.9 * run function wl:ui/gun_bench/sort {c:9}
execute store result score #n_barrel wl.v if items block ~ ~ ~ container.9 *
scoreboard players set #k_bolt wl.v 0
execute if items block ~ ~ ~ container.2 *[minecraft:custom_data~{wl:"bolt"}] run scoreboard players set #k_bolt wl.v 1
execute if score #k_bolt wl.v matches 0 if items block ~ ~ ~ container.2 * run function wl:ui/gun_bench/sort {c:2}
execute store result score #n_bolt wl.v if items block ~ ~ ~ container.2 *
scoreboard players set #k_receiver wl.v 0
execute if items block ~ ~ ~ container.11 *[minecraft:custom_data~{wl:"receiver"}] run scoreboard players set #k_receiver wl.v 1
execute if score #k_receiver wl.v matches 0 if items block ~ ~ ~ container.11 * run function wl:ui/gun_bench/sort {c:11}
execute store result score #n_receiver wl.v if items block ~ ~ ~ container.11 *
scoreboard players set #k_magazine wl.v 0
execute if items block ~ ~ ~ container.20 *[minecraft:custom_data~{wl:"magazine"}] run scoreboard players set #k_magazine wl.v 1
execute if score #k_magazine wl.v matches 0 if items block ~ ~ ~ container.20 * run function wl:ui/gun_bench/sort {c:20}
execute store result score #n_magazine wl.v if items block ~ ~ ~ container.20 *
scoreboard players set #k_trigger wl.v 0
execute if items block ~ ~ ~ container.22 *[minecraft:custom_data~{wl:"trigger"}] run scoreboard players set #k_trigger wl.v 1
execute if score #k_trigger wl.v matches 0 if items block ~ ~ ~ container.22 * run function wl:ui/gun_bench/sort {c:22}
execute store result score #n_trigger wl.v if items block ~ ~ ~ container.22 *
scoreboard players set #k_stock wl.v 0
execute if items block ~ ~ ~ container.14 *[minecraft:custom_data~{wl:"stock"}] run scoreboard players set #k_stock wl.v 1
execute if score #k_stock wl.v matches 0 if items block ~ ~ ~ container.14 * run function wl:ui/gun_bench/sort {c:14}
execute store result score #n_stock wl.v if items block ~ ~ ~ container.14 *
scoreboard players set #k_extra wl.v 0
execute if items block ~ ~ ~ container.4 *[minecraft:custom_data~{wl:"steel"}] run scoreboard players set #k_extra wl.v 1
execute if items block ~ ~ ~ container.4 *[minecraft:custom_data~{wl:"scrap"}] run scoreboard players set #k_extra wl.v 2
execute if score #k_extra wl.v matches 0 if items block ~ ~ ~ container.4 * run function wl:ui/gun_bench/sort {c:4}
execute store result score #n_extra wl.v if items block ~ ~ ~ container.4 *
scoreboard players set #r wl.v -1
execute if score @s wl.want matches 0.. run scoreboard players set #r wl.v -2
execute if score @s wl.want matches 0.. run scoreboard players operation #r wl.v -= @s wl.want
execute if score #k_barrel wl.v matches 1 if score #k_bolt wl.v matches 0 if score #k_receiver wl.v matches 1 if score #k_magazine wl.v matches 1 if score #k_trigger wl.v matches 1 if score #k_stock wl.v matches 0 if score #k_extra wl.v matches 0 run function wl:ui/gun_bench/fits_83
execute if score #k_barrel wl.v matches 1 if score #k_bolt wl.v matches 0 if score #k_receiver wl.v matches 1 if score #k_magazine wl.v matches 0 if score #k_trigger wl.v matches 1 if score #k_stock wl.v matches 0 if score #k_extra wl.v matches 1 run function wl:ui/gun_bench/fits_84
execute if score #k_barrel wl.v matches 1 if score #k_bolt wl.v matches 0 if score #k_receiver wl.v matches 1 if score #k_magazine wl.v matches 1 if score #k_trigger wl.v matches 1 if score #k_stock wl.v matches 0 if score #k_extra wl.v matches 2 run function wl:ui/gun_bench/fits_85
execute if score #k_barrel wl.v matches 1 if score #k_bolt wl.v matches 0 if score #k_receiver wl.v matches 1 if score #k_magazine wl.v matches 0 if score #k_trigger wl.v matches 1 if score #k_stock wl.v matches 1 if score #k_extra wl.v matches 0 run function wl:ui/gun_bench/fits_86
execute if score #k_barrel wl.v matches 1 if score #k_bolt wl.v matches 1 if score #k_receiver wl.v matches 1 if score #k_magazine wl.v matches 1 if score #k_trigger wl.v matches 1 if score #k_stock wl.v matches 1 if score #k_extra wl.v matches 0 run function wl:ui/gun_bench/fits_87
execute if score #k_barrel wl.v matches 2 if score #k_bolt wl.v matches 1 if score #k_receiver wl.v matches 1 if score #k_magazine wl.v matches 1 if score #k_trigger wl.v matches 1 if score #k_stock wl.v matches 1 if score #k_extra wl.v matches 0 run function wl:ui/gun_bench/fits_88
execute if score #k_barrel wl.v matches 2 if score #k_bolt wl.v matches 1 if score #k_receiver wl.v matches 1 if score #k_magazine wl.v matches 1 if score #k_trigger wl.v matches 1 if score #k_stock wl.v matches 1 if score #k_extra wl.v matches 1 run function wl:ui/gun_bench/fits_89
execute if score #k_barrel wl.v matches 2 if score #k_bolt wl.v matches 1 if score #k_receiver wl.v matches 1 if score #k_magazine wl.v matches 1 if score #k_trigger wl.v matches 1 if score #k_stock wl.v matches 1 if score #k_extra wl.v matches 2 run function wl:ui/gun_bench/fits_90
execute unless items block ~ ~ ~ container.17 * run scoreboard players set @s wl.made -1
execute if score @s wl.made matches -1 if items block ~ ~ ~ container.17 * run function wl:ui/gun_bench/sort {c:17}
execute unless score @s wl.made = #r wl.v run function wl:ui/gun_bench/show
