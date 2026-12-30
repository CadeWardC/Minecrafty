data remove storage wl:ui d
execute store result score #engine wl.v run clear @s *[minecraft:custom_data~{wl:"engine"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"engine"}]
execute store result storage wl:ui d.engine int 1 run scoreboard players operation #engine wl.v += #m wl.v
execute store result score #v8 wl.v run clear @s *[minecraft:custom_data~{wl:"v8"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"v8"}]
execute store result storage wl:ui d.v8 int 1 run scoreboard players operation #v8 wl.v += #m wl.v
execute store result score #gearbox wl.v run clear @s *[minecraft:custom_data~{wl:"gearbox"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.11 *[minecraft:custom_data~{wl:"gearbox"}]
execute store result storage wl:ui d.gearbox int 1 run scoreboard players operation #gearbox wl.v += #m wl.v
execute store result score #chassis wl.v run clear @s *[minecraft:custom_data~{wl:"chassis"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.12 *[minecraft:custom_data~{wl:"chassis"}]
execute store result storage wl:ui d.chassis int 1 run scoreboard players operation #chassis wl.v += #m wl.v
execute store result score #battery wl.v run clear @s *[minecraft:custom_data~{wl:"battery"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.13 *[minecraft:custom_data~{wl:"battery"}]
execute store result storage wl:ui d.battery int 1 run scoreboard players operation #battery wl.v += #m wl.v
execute store result score #wheel wl.v run clear @s *[minecraft:custom_data~{wl:"wheel"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.1 *[minecraft:custom_data~{wl:"wheel"}]
execute store result storage wl:ui d.wheel int 1 run scoreboard players operation #wheel wl.v += #m wl.v
execute store result score #suspension wl.v run clear @s *[minecraft:custom_data~{wl:"suspension"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.19 *[minecraft:custom_data~{wl:"suspension"}]
execute store result storage wl:ui d.suspension int 1 run scoreboard players operation #suspension wl.v += #m wl.v
execute store result score #steel wl.v run clear @s *[minecraft:custom_data~{wl:"steel"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.3 *[minecraft:custom_data~{wl:"steel"}]
execute store result storage wl:ui d.steel int 1 run scoreboard players operation #steel wl.v += #m wl.v
execute store result score #scrap wl.v run clear @s *[minecraft:custom_data~{wl:"scrap"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.5 *[minecraft:custom_data~{wl:"scrap"}]
execute store result storage wl:ui d.scrap int 1 run scoreboard players operation #scrap wl.v += #m wl.v
execute store result score #glass wl.v run clear @s minecraft:glass 0
execute store result score #m wl.v if items block ~ ~ ~ container.5 minecraft:glass
execute store result storage wl:ui d.glass int 1 run scoreboard players operation #glass wl.v += #m wl.v
execute store result score #armor_plates wl.v run clear @s *[minecraft:custom_data~{wl:"armor_plates"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.5 *[minecraft:custom_data~{wl:"armor_plates"}]
execute store result storage wl:ui d.armor_plates int 1 run scoreboard players operation #armor_plates wl.v += #m wl.v
execute store result score #rubber wl.v run clear @s *[minecraft:custom_data~{wl:"rubber"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.5 *[minecraft:custom_data~{wl:"rubber"}]
execute store result storage wl:ui d.rubber int 1 run scoreboard players operation #rubber wl.v += #m wl.v
execute store result score #acid wl.v run clear @s *[minecraft:custom_data~{wl:"acid"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.5 *[minecraft:custom_data~{wl:"acid"}]
execute store result storage wl:ui d.acid int 1 run scoreboard players operation #acid wl.v += #m wl.v
execute store result score #turret wl.v run clear @s *[minecraft:custom_data~{wl:"turret"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.5 *[minecraft:custom_data~{wl:"turret"}]
execute store result storage wl:ui d.turret int 1 run scoreboard players operation #turret wl.v += #m wl.v
execute store result score #gunpowder wl.v run clear @s minecraft:gunpowder 0
execute store result score #m wl.v if items block ~ ~ ~ container.23 minecraft:gunpowder
execute store result storage wl:ui d.gunpowder int 1 run scoreboard players operation #gunpowder wl.v += #m wl.v
execute store result score #circuit wl.v run clear @s *[minecraft:custom_data~{wl:"circuit"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.23 *[minecraft:custom_data~{wl:"circuit"}]
execute store result storage wl:ui d.circuit int 1 run scoreboard players operation #circuit wl.v += #m wl.v
execute store result score #titanium wl.v run clear @s *[minecraft:custom_data~{wl:"titanium"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.23 *[minecraft:custom_data~{wl:"titanium"}]
execute store result storage wl:ui d.titanium int 1 run scoreboard players operation #titanium wl.v += #m wl.v
data modify storage wl:ui d.c92 set value "gray"
execute if score #engine wl.v matches 1.. if score #battery wl.v matches 1.. if score #wheel wl.v matches 2.. if score #steel wl.v matches 3.. run data modify storage wl:ui d.c92 set value "green"
data modify storage wl:ui d.c93 set value "gray"
execute if score #engine wl.v matches 1.. if score #chassis wl.v matches 1.. if score #battery wl.v matches 1.. if score #wheel wl.v matches 4.. if score #steel wl.v matches 4.. run data modify storage wl:ui d.c93 set value "green"
data modify storage wl:ui d.c94 set value "gray"
execute if score #v8 wl.v matches 1.. if score #gearbox wl.v matches 1.. if score #chassis wl.v matches 1.. if score #battery wl.v matches 1.. if score #wheel wl.v matches 4.. if score #suspension wl.v matches 1.. if score #steel wl.v matches 4.. run data modify storage wl:ui d.c94 set value "green"
data modify storage wl:ui d.c95 set value "gray"
execute if score #engine wl.v matches 2.. if score #gearbox wl.v matches 1.. if score #chassis wl.v matches 2.. if score #battery wl.v matches 1.. if score #wheel wl.v matches 4.. if score #suspension wl.v matches 1.. if score #steel wl.v matches 8.. if score #scrap wl.v matches 4.. run data modify storage wl:ui d.c95 set value "green"
data modify storage wl:ui d.c96 set value "gray"
execute if score #engine wl.v matches 1.. if score #gearbox wl.v matches 1.. if score #chassis wl.v matches 2.. if score #battery wl.v matches 1.. if score #wheel wl.v matches 4.. if score #suspension wl.v matches 1.. if score #steel wl.v matches 12.. if score #glass wl.v matches 4.. run data modify storage wl:ui d.c96 set value "green"
data modify storage wl:ui d.c97 set value "gray"
execute if score #engine wl.v matches 1.. if score #gearbox wl.v matches 1.. if score #chassis wl.v matches 1.. if score #battery wl.v matches 1.. if score #wheel wl.v matches 4.. if score #steel wl.v matches 14.. if score #titanium wl.v matches 3.. run data modify storage wl:ui d.c97 set value "green"
data modify storage wl:ui d.c98 set value "gray"
execute if score #v8 wl.v matches 2.. if score #gearbox wl.v matches 2.. if score #chassis wl.v matches 3.. if score #battery wl.v matches 2.. if score #wheel wl.v matches 6.. if score #suspension wl.v matches 2.. if score #steel wl.v matches 12.. if score #armor_plates wl.v matches 1.. run data modify storage wl:ui d.c98 set value "green"
data modify storage wl:ui d.c99 set value "gray"
execute if score #steel wl.v matches 10.. if score #scrap wl.v matches 6.. run data modify storage wl:ui d.c99 set value "green"
data modify storage wl:ui d.c100 set value "gray"
execute if score #steel wl.v matches 16.. if score #rubber wl.v matches 2.. run data modify storage wl:ui d.c100 set value "green"
data modify storage wl:ui d.c101 set value "gray"
execute if score #steel wl.v matches 4.. if score #acid wl.v matches 2.. if score #gunpowder wl.v matches 6.. run data modify storage wl:ui d.c101 set value "green"
data modify storage wl:ui d.c102 set value "gray"
execute if score #steel wl.v matches 6.. if score #turret wl.v matches 1.. if score #circuit wl.v matches 1.. run data modify storage wl:ui d.c102 set value "green"
function wl:ui/garage_bench/list_show with storage wl:ui d
