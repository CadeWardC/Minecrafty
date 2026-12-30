data remove storage wl:ui d
execute store result score #steel wl.v run clear @s *[minecraft:custom_data~{wl:"steel"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"steel"}]
execute store result storage wl:ui d.steel int 1 run scoreboard players operation #steel wl.v += #m wl.v
execute store result score #plastic wl.v run clear @s *[minecraft:custom_data~{wl:"plastic"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"plastic"}]
execute store result storage wl:ui d.plastic int 1 run scoreboard players operation #plastic wl.v += #m wl.v
execute store result score #sorter wl.v run clear @s *[minecraft:custom_data~{wl:"sorter"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"sorter"}]
execute store result storage wl:ui d.sorter int 1 run scoreboard players operation #sorter wl.v += #m wl.v
execute store result score #copper_wire wl.v run clear @s *[minecraft:custom_data~{wl:"copper_wire"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.3 *[minecraft:custom_data~{wl:"copper_wire"}]
execute store result storage wl:ui d.copper_wire int 1 run scoreboard players operation #copper_wire wl.v += #m wl.v
execute store result score #circuit wl.v run clear @s *[minecraft:custom_data~{wl:"circuit"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.12 *[minecraft:custom_data~{wl:"circuit"}]
execute store result storage wl:ui d.circuit int 1 run scoreboard players operation #circuit wl.v += #m wl.v
execute store result score #control_panel wl.v run clear @s *[minecraft:custom_data~{wl:"control_panel"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.12 *[minecraft:custom_data~{wl:"control_panel"}]
execute store result storage wl:ui d.control_panel int 1 run scoreboard players operation #control_panel wl.v += #m wl.v
execute store result score #battery wl.v run clear @s *[minecraft:custom_data~{wl:"battery"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.21 *[minecraft:custom_data~{wl:"battery"}]
execute store result storage wl:ui d.battery int 1 run scoreboard players operation #battery wl.v += #m wl.v
execute store result score #transformer wl.v run clear @s *[minecraft:custom_data~{wl:"transformer"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.21 *[minecraft:custom_data~{wl:"transformer"}]
execute store result storage wl:ui d.transformer int 1 run scoreboard players operation #transformer wl.v += #m wl.v
execute store result score #motor wl.v run clear @s *[minecraft:custom_data~{wl:"motor"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.14 *[minecraft:custom_data~{wl:"motor"}]
execute store result storage wl:ui d.motor int 1 run scoreboard players operation #motor wl.v += #m wl.v
execute store result score #engine wl.v run clear @s *[minecraft:custom_data~{wl:"engine"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.14 *[minecraft:custom_data~{wl:"engine"}]
execute store result storage wl:ui d.engine int 1 run scoreboard players operation #engine wl.v += #m wl.v
execute store result score #glass wl.v run clear @s minecraft:glass 0
execute store result score #m wl.v if items block ~ ~ ~ container.1 minecraft:glass
execute store result storage wl:ui d.glass int 1 run scoreboard players operation #glass wl.v += #m wl.v
execute store result score #rubber wl.v run clear @s *[minecraft:custom_data~{wl:"rubber"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.1 *[minecraft:custom_data~{wl:"rubber"}]
execute store result storage wl:ui d.rubber int 1 run scoreboard players operation #rubber wl.v += #m wl.v
execute store result score #redstone wl.v run clear @s minecraft:redstone 0
execute store result score #m wl.v if items block ~ ~ ~ container.1 minecraft:redstone
execute store result storage wl:ui d.redstone int 1 run scoreboard players operation #redstone wl.v += #m wl.v
execute store result score #scrap wl.v run clear @s *[minecraft:custom_data~{wl:"scrap"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.1 *[minecraft:custom_data~{wl:"scrap"}]
execute store result storage wl:ui d.scrap int 1 run scoreboard players operation #scrap wl.v += #m wl.v
execute store result score #titanium wl.v run clear @s *[minecraft:custom_data~{wl:"titanium"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.1 *[minecraft:custom_data~{wl:"titanium"}]
execute store result storage wl:ui d.titanium int 1 run scoreboard players operation #titanium wl.v += #m wl.v
execute store result score #stick wl.v run clear @s minecraft:stick 0
execute store result score #m wl.v if items block ~ ~ ~ container.1 minecraft:stick
execute store result storage wl:ui d.stick int 1 run scoreboard players operation #stick wl.v += #m wl.v
execute store result score #acid wl.v run clear @s *[minecraft:custom_data~{wl:"acid"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.1 *[minecraft:custom_data~{wl:"acid"}]
execute store result storage wl:ui d.acid int 1 run scoreboard players operation #acid wl.v += #m wl.v
execute store result score #gunpowder wl.v run clear @s minecraft:gunpowder 0
execute store result score #m wl.v if items block ~ ~ ~ container.1 minecraft:gunpowder
execute store result storage wl:ui d.gunpowder int 1 run scoreboard players operation #gunpowder wl.v += #m wl.v
execute store result score #medkit wl.v run clear @s *[minecraft:custom_data~{wl:"medkit"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.1 *[minecraft:custom_data~{wl:"medkit"}]
execute store result storage wl:ui d.medkit int 1 run scoreboard players operation #medkit wl.v += #m wl.v
execute store result score #wheel wl.v run clear @s *[minecraft:custom_data~{wl:"wheel"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.23 *[minecraft:custom_data~{wl:"wheel"}]
execute store result storage wl:ui d.wheel int 1 run scoreboard players operation #wheel wl.v += #m wl.v
execute store result score #lens wl.v run clear @s *[minecraft:custom_data~{wl:"lens"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.23 *[minecraft:custom_data~{wl:"lens"}]
execute store result storage wl:ui d.lens int 1 run scoreboard players operation #lens wl.v += #m wl.v
execute store result score #rope wl.v run clear @s *[minecraft:custom_data~{wl:"rope"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.23 *[minecraft:custom_data~{wl:"rope"}]
execute store result storage wl:ui d.rope int 1 run scoreboard players operation #rope wl.v += #m wl.v
execute store result score #silicon wl.v run clear @s *[minecraft:custom_data~{wl:"silicon"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.23 *[minecraft:custom_data~{wl:"silicon"}]
execute store result storage wl:ui d.silicon int 1 run scoreboard players operation #silicon wl.v += #m wl.v
data modify storage wl:ui d.c107 set value "gray"
execute if score #copper_wire wl.v matches 3.. if score #rubber wl.v matches 1.. run data modify storage wl:ui d.c107 set value "green"
data modify storage wl:ui d.c108 set value "gray"
execute if score #steel wl.v matches 6.. if score #copper_wire wl.v matches 6.. if score #engine wl.v matches 1.. if score #rubber wl.v matches 2.. run data modify storage wl:ui d.c108 set value "green"
data modify storage wl:ui d.c109 set value "gray"
execute if score #steel wl.v matches 2.. if score #circuit wl.v matches 1.. if score #glass wl.v matches 3.. if score #silicon wl.v matches 4.. run data modify storage wl:ui d.c109 set value "green"
data modify storage wl:ui d.c110 set value "gray"
execute if score #steel wl.v matches 4.. if score #copper_wire wl.v matches 4.. if score #battery wl.v matches 2.. if score #acid wl.v matches 3.. run data modify storage wl:ui d.c110 set value "green"
data modify storage wl:ui d.c111 set value "gray"
execute if score #steel wl.v matches 1.. if score #copper_wire wl.v matches 2.. if score #stick wl.v matches 8.. run data modify storage wl:ui d.c111 set value "green"
data modify storage wl:ui d.c112 set value "gray"
execute if score #steel wl.v matches 1.. if score #copper_wire wl.v matches 2.. if score #redstone wl.v matches 1.. run data modify storage wl:ui d.c112 set value "green"
data modify storage wl:ui d.c113 set value "gray"
execute if score #steel wl.v matches 1.. if score #copper_wire wl.v matches 2.. if score #glass wl.v matches 2.. run data modify storage wl:ui d.c113 set value "green"
data modify storage wl:ui d.c114 set value "gray"
execute if score #steel wl.v matches 3.. if score #circuit wl.v matches 1.. if score #glass wl.v matches 2.. if score #lens wl.v matches 1.. run data modify storage wl:ui d.c114 set value "green"
data modify storage wl:ui d.c115 set value "gray"
execute if score #steel wl.v matches 2.. if score #copper_wire wl.v matches 4.. if score #rubber wl.v matches 1.. run data modify storage wl:ui d.c115 set value "green"
data modify storage wl:ui d.c116 set value "gray"
execute if score #steel wl.v matches 20.. if score #control_panel wl.v matches 1.. if score #transformer wl.v matches 3.. if score #motor wl.v matches 1.. if score #titanium wl.v matches 6.. run data modify storage wl:ui d.c116 set value "green"
data modify storage wl:ui d.c117 set value "gray"
execute if score #steel wl.v matches 5.. if score #motor wl.v matches 1.. if score #rubber wl.v matches 4.. if score #wheel wl.v matches 2.. run data modify storage wl:ui d.c117 set value "green"
data modify storage wl:ui d.c118 set value "gray"
execute if score #steel wl.v matches 3.. if score #copper_wire wl.v matches 4.. if score #circuit wl.v matches 1.. run data modify storage wl:ui d.c118 set value "green"
data modify storage wl:ui d.c119 set value "gray"
execute if score #steel wl.v matches 4.. if score #circuit wl.v matches 1.. if score #motor wl.v matches 1.. run data modify storage wl:ui d.c119 set value "green"
data modify storage wl:ui d.c120 set value "gray"
execute if score #steel wl.v matches 2.. if score #copper_wire wl.v matches 2.. if score #circuit wl.v matches 1.. if score #battery wl.v matches 1.. if score #redstone wl.v matches 2.. run data modify storage wl:ui d.c120 set value "green"
data modify storage wl:ui d.c121 set value "gray"
execute if score #steel wl.v matches 3.. if score #motor wl.v matches 1.. if score #rubber wl.v matches 3.. run data modify storage wl:ui d.c121 set value "green"
data modify storage wl:ui d.c122 set value "gray"
execute if score #steel wl.v matches 4.. if score #motor wl.v matches 1.. if score #rope wl.v matches 2.. run data modify storage wl:ui d.c122 set value "green"
data modify storage wl:ui d.c123 set value "gray"
execute if score #steel wl.v matches 3.. if score #copper_wire wl.v matches 2.. if score #circuit wl.v matches 1.. if score #motor wl.v matches 1.. run data modify storage wl:ui d.c123 set value "green"
data modify storage wl:ui d.c124 set value "gray"
execute if score #sorter wl.v matches 1.. if score #copper_wire wl.v matches 4.. if score #circuit wl.v matches 2.. if score #lens wl.v matches 1.. run data modify storage wl:ui d.c124 set value "green"
data modify storage wl:ui d.c125 set value "gray"
execute if score #steel wl.v matches 3.. if score #copper_wire wl.v matches 2.. if score #motor wl.v matches 1.. run data modify storage wl:ui d.c125 set value "green"
data modify storage wl:ui d.c126 set value "gray"
execute if score #steel wl.v matches 1.. if score #copper_wire wl.v matches 3.. run data modify storage wl:ui d.c126 set value "green"
data modify storage wl:ui d.c127 set value "gray"
execute if score #steel wl.v matches 2.. if score #copper_wire wl.v matches 2.. if score #circuit wl.v matches 1.. if score #redstone wl.v matches 1.. if score #lens wl.v matches 1.. run data modify storage wl:ui d.c127 set value "green"
data modify storage wl:ui d.c128 set value "gray"
execute if score #steel wl.v matches 8.. if score #circuit wl.v matches 1.. if score #motor wl.v matches 1.. if score #scrap wl.v matches 8.. run data modify storage wl:ui d.c128 set value "green"
data modify storage wl:ui d.c129 set value "gray"
execute if score #steel wl.v matches 10.. if score #circuit wl.v matches 1.. if score #motor wl.v matches 2.. if score #rubber wl.v matches 2.. run data modify storage wl:ui d.c129 set value "green"
data modify storage wl:ui d.c130 set value "gray"
execute if score #steel wl.v matches 12.. if score #circuit wl.v matches 1.. if score #motor wl.v matches 2.. if score #wheel wl.v matches 2.. run data modify storage wl:ui d.c130 set value "green"
data modify storage wl:ui d.c131 set value "gray"
execute if score #steel wl.v matches 5.. if score #circuit wl.v matches 1.. if score #transformer wl.v matches 1.. if score #rubber wl.v matches 2.. run data modify storage wl:ui d.c131 set value "green"
data modify storage wl:ui d.c132 set value "gray"
execute if score #steel wl.v matches 12.. if score #circuit wl.v matches 1.. if score #transformer wl.v matches 1.. if score #motor wl.v matches 1.. if score #glass wl.v matches 2.. run data modify storage wl:ui d.c132 set value "green"
data modify storage wl:ui d.c133 set value "gray"
execute if score #steel wl.v matches 6.. if score #circuit wl.v matches 1.. if score #transformer wl.v matches 1.. if score #glass wl.v matches 6.. run data modify storage wl:ui d.c133 set value "green"
data modify storage wl:ui d.c134 set value "gray"
execute if score #steel wl.v matches 3.. if score #copper_wire wl.v matches 4.. if score #circuit wl.v matches 2.. if score #battery wl.v matches 1.. run data modify storage wl:ui d.c134 set value "green"
data modify storage wl:ui d.c135 set value "gray"
execute if score #steel wl.v matches 2.. if score #copper_wire wl.v matches 2.. if score #circuit wl.v matches 1.. if score #lens wl.v matches 1.. run data modify storage wl:ui d.c135 set value "green"
data modify storage wl:ui d.c136 set value "gray"
execute if score #steel wl.v matches 3.. if score #circuit wl.v matches 2.. if score #glass wl.v matches 2.. run data modify storage wl:ui d.c136 set value "green"
data modify storage wl:ui d.c137 set value "gray"
execute if score #steel wl.v matches 5.. if score #circuit wl.v matches 1.. if score #transformer wl.v matches 1.. if score #medkit wl.v matches 1.. run data modify storage wl:ui d.c137 set value "green"
data modify storage wl:ui d.c138 set value "gray"
execute if score #steel wl.v matches 2.. if score #circuit wl.v matches 1.. if score #battery wl.v matches 1.. if score #motor wl.v matches 1.. if score #gunpowder wl.v matches 8.. if score #wheel wl.v matches 1.. run data modify storage wl:ui d.c138 set value "green"
data modify storage wl:ui d.c139 set value "gray"
execute if score #plastic wl.v matches 6.. if score #circuit wl.v matches 2.. if score #battery wl.v matches 1.. if score #motor wl.v matches 2.. if score #titanium wl.v matches 2.. if score #lens wl.v matches 1.. run data modify storage wl:ui d.c139 set value "green"
data modify storage wl:ui d.c140 set value "gray"
execute if score #steel wl.v matches 2.. if score #copper_wire wl.v matches 6.. if score #wheel wl.v matches 1.. run data modify storage wl:ui d.c140 set value "green"
function wl:ui/elec_bench/list_show with storage wl:ui d
