data remove storage wl:ui d
execute store result score #barrel wl.v run clear @s *[minecraft:custom_data~{wl:"barrel"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.9 *[minecraft:custom_data~{wl:"barrel"}]
execute store result storage wl:ui d.barrel int 1 run scoreboard players operation #barrel wl.v += #m wl.v
execute store result score #rifled_barrel wl.v run clear @s *[minecraft:custom_data~{wl:"rifled_barrel"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.9 *[minecraft:custom_data~{wl:"rifled_barrel"}]
execute store result storage wl:ui d.rifled_barrel int 1 run scoreboard players operation #rifled_barrel wl.v += #m wl.v
execute store result score #bolt wl.v run clear @s *[minecraft:custom_data~{wl:"bolt"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.2 *[minecraft:custom_data~{wl:"bolt"}]
execute store result storage wl:ui d.bolt int 1 run scoreboard players operation #bolt wl.v += #m wl.v
execute store result score #receiver wl.v run clear @s *[minecraft:custom_data~{wl:"receiver"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.11 *[minecraft:custom_data~{wl:"receiver"}]
execute store result storage wl:ui d.receiver int 1 run scoreboard players operation #receiver wl.v += #m wl.v
execute store result score #magazine wl.v run clear @s *[minecraft:custom_data~{wl:"magazine"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.20 *[minecraft:custom_data~{wl:"magazine"}]
execute store result storage wl:ui d.magazine int 1 run scoreboard players operation #magazine wl.v += #m wl.v
execute store result score #trigger wl.v run clear @s *[minecraft:custom_data~{wl:"trigger"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.22 *[minecraft:custom_data~{wl:"trigger"}]
execute store result storage wl:ui d.trigger int 1 run scoreboard players operation #trigger wl.v += #m wl.v
execute store result score #stock wl.v run clear @s *[minecraft:custom_data~{wl:"stock"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.14 *[minecraft:custom_data~{wl:"stock"}]
execute store result storage wl:ui d.stock int 1 run scoreboard players operation #stock wl.v += #m wl.v
execute store result score #steel wl.v run clear @s *[minecraft:custom_data~{wl:"steel"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.4 *[minecraft:custom_data~{wl:"steel"}]
execute store result storage wl:ui d.steel int 1 run scoreboard players operation #steel wl.v += #m wl.v
execute store result score #scrap wl.v run clear @s *[minecraft:custom_data~{wl:"scrap"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.4 *[minecraft:custom_data~{wl:"scrap"}]
execute store result storage wl:ui d.scrap int 1 run scoreboard players operation #scrap wl.v += #m wl.v
data modify storage wl:ui d.c80 set value "gray"
execute if score #barrel wl.v matches 1.. if score #receiver wl.v matches 1.. if score #magazine wl.v matches 1.. if score #trigger wl.v matches 1.. run data modify storage wl:ui d.c80 set value "green"
data modify storage wl:ui d.c81 set value "gray"
execute if score #barrel wl.v matches 1.. if score #receiver wl.v matches 1.. if score #trigger wl.v matches 1.. if score #steel wl.v matches 4.. run data modify storage wl:ui d.c81 set value "green"
data modify storage wl:ui d.c82 set value "gray"
execute if score #barrel wl.v matches 1.. if score #receiver wl.v matches 1.. if score #magazine wl.v matches 2.. if score #trigger wl.v matches 1.. if score #scrap wl.v matches 4.. run data modify storage wl:ui d.c82 set value "green"
data modify storage wl:ui d.c83 set value "gray"
execute if score #barrel wl.v matches 2.. if score #receiver wl.v matches 1.. if score #trigger wl.v matches 1.. if score #stock wl.v matches 1.. run data modify storage wl:ui d.c83 set value "green"
data modify storage wl:ui d.c84 set value "gray"
execute if score #barrel wl.v matches 2.. if score #bolt wl.v matches 1.. if score #receiver wl.v matches 1.. if score #magazine wl.v matches 1.. if score #trigger wl.v matches 1.. if score #stock wl.v matches 1.. run data modify storage wl:ui d.c84 set value "green"
data modify storage wl:ui d.c85 set value "gray"
execute if score #rifled_barrel wl.v matches 1.. if score #bolt wl.v matches 1.. if score #receiver wl.v matches 1.. if score #magazine wl.v matches 2.. if score #trigger wl.v matches 1.. if score #stock wl.v matches 1.. run data modify storage wl:ui d.c85 set value "green"
data modify storage wl:ui d.c86 set value "gray"
execute if score #rifled_barrel wl.v matches 2.. if score #bolt wl.v matches 1.. if score #receiver wl.v matches 1.. if score #magazine wl.v matches 1.. if score #trigger wl.v matches 1.. if score #stock wl.v matches 1.. if score #steel wl.v matches 2.. run data modify storage wl:ui d.c86 set value "green"
data modify storage wl:ui d.c87 set value "gray"
execute if score #rifled_barrel wl.v matches 2.. if score #bolt wl.v matches 2.. if score #receiver wl.v matches 2.. if score #magazine wl.v matches 4.. if score #trigger wl.v matches 1.. if score #stock wl.v matches 1.. if score #scrap wl.v matches 6.. run data modify storage wl:ui d.c87 set value "green"
function wl:ui/gun_bench/list_show with storage wl:ui d
