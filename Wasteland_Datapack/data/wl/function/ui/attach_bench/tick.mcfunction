execute unless entity @s[tag=wl.open] run function wl:ui/open
execute if items block ~ ~ ~ container.0 * run function wl:ui/attach_bench/sort {c:0}
execute if items block ~ ~ ~ container.1 * run function wl:ui/attach_bench/sort {c:1}
execute if items block ~ ~ ~ container.2 * run function wl:ui/attach_bench/sort {c:2}
execute if items block ~ ~ ~ container.4 * run function wl:ui/attach_bench/sort {c:4}
execute if items block ~ ~ ~ container.5 * run function wl:ui/attach_bench/sort {c:5}
execute if items block ~ ~ ~ container.6 * run function wl:ui/attach_bench/sort {c:6}
execute if items block ~ ~ ~ container.7 * run function wl:ui/attach_bench/sort {c:7}
execute if items block ~ ~ ~ container.8 * run function wl:ui/attach_bench/sort {c:8}
execute if items block ~ ~ ~ container.9 * run function wl:ui/attach_bench/sort {c:9}
execute if items block ~ ~ ~ container.11 * run function wl:ui/attach_bench/sort {c:11}
execute if items block ~ ~ ~ container.13 * run function wl:ui/attach_bench/sort {c:13}
execute if items block ~ ~ ~ container.15 * run function wl:ui/attach_bench/sort {c:15}
execute if items block ~ ~ ~ container.16 * run function wl:ui/attach_bench/sort {c:16}
execute if items block ~ ~ ~ container.17 * run function wl:ui/attach_bench/sort {c:17}
execute if items block ~ ~ ~ container.18 * run function wl:ui/attach_bench/sort {c:18}
execute if items block ~ ~ ~ container.19 * run function wl:ui/attach_bench/sort {c:19}
execute if items block ~ ~ ~ container.23 * run function wl:ui/attach_bench/sort {c:23}
execute if items block ~ ~ ~ container.24 * run function wl:ui/attach_bench/sort {c:24}
execute if items block ~ ~ ~ container.25 * run function wl:ui/attach_bench/sort {c:25}
execute if items block ~ ~ ~ container.26 * run function wl:ui/attach_bench/sort {c:26}
execute if items block ~ ~ ~ container.12 * unless items block ~ ~ ~ container.12 *[minecraft:custom_data~{gun:{}}] run function wl:ui/attach_bench/sort {c:12}
execute unless items block ~ ~ ~ container.12 * if score @s wl.made matches 0.. run return run function wl:ui/attach_bench/gone
execute unless items block ~ ~ ~ container.12 * run return 0
scoreboard players set #g wl.v -2
execute store result score #g wl.v run data get block ~ ~ ~ Items[{Slot:12b}].components."minecraft:custom_data".wl_in
execute unless score #g wl.v = @s wl.made run return run function wl:ui/attach_bench/new
function wl:ui/attach_bench/read
scoreboard players set #new wl.v 0
function wl:ui/attach_bench/look_scope
function wl:ui/attach_bench/look_mz
function wl:ui/attach_bench/look_rail
function wl:ui/attach_bench/look_mg
function wl:ui/attach_bench/look_tr
function wl:ui/attach_bench/look_ch
execute if score #new wl.v matches 1 run function wl:ui/attach_bench/remake
