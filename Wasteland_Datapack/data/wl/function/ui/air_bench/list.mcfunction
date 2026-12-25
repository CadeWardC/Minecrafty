data remove storage wl:ui d
execute store result score #propeller wl.v run clear @s *[minecraft:custom_data~{wl:"propeller"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.9 *[minecraft:custom_data~{wl:"propeller"}]
execute store result storage wl:ui d.propeller int 1 run scoreboard players operation #propeller wl.v += #m wl.v
execute store result score #rotor wl.v run clear @s *[minecraft:custom_data~{wl:"rotor"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.9 *[minecraft:custom_data~{wl:"rotor"}]
execute store result storage wl:ui d.rotor int 1 run scoreboard players operation #rotor wl.v += #m wl.v
execute store result score #engine wl.v run clear @s *[minecraft:custom_data~{wl:"engine"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"engine"}]
execute store result storage wl:ui d.engine int 1 run scoreboard players operation #engine wl.v += #m wl.v
execute store result score #turbine wl.v run clear @s *[minecraft:custom_data~{wl:"turbine"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"turbine"}]
execute store result storage wl:ui d.turbine int 1 run scoreboard players operation #turbine wl.v += #m wl.v
execute store result score #control_panel wl.v run clear @s *[minecraft:custom_data~{wl:"control_panel"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.11 *[minecraft:custom_data~{wl:"control_panel"}]
execute store result storage wl:ui d.control_panel int 1 run scoreboard players operation #control_panel wl.v += #m wl.v
execute store result score #chassis wl.v run clear @s *[minecraft:custom_data~{wl:"chassis"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.12 *[minecraft:custom_data~{wl:"chassis"}]
execute store result storage wl:ui d.chassis int 1 run scoreboard players operation #chassis wl.v += #m wl.v
execute store result score #wing wl.v run clear @s *[minecraft:custom_data~{wl:"wing"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.3 *[minecraft:custom_data~{wl:"wing"}]
execute store result storage wl:ui d.wing int 1 run scoreboard players operation #wing wl.v += #m wl.v
execute store result score #landing_gear wl.v run clear @s *[minecraft:custom_data~{wl:"landing_gear"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.21 *[minecraft:custom_data~{wl:"landing_gear"}]
execute store result storage wl:ui d.landing_gear int 1 run scoreboard players operation #landing_gear wl.v += #m wl.v
execute store result score #battery wl.v run clear @s *[minecraft:custom_data~{wl:"battery"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.13 *[minecraft:custom_data~{wl:"battery"}]
execute store result storage wl:ui d.battery int 1 run scoreboard players operation #battery wl.v += #m wl.v
execute store result score #steel wl.v run clear @s *[minecraft:custom_data~{wl:"steel"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.5 *[minecraft:custom_data~{wl:"steel"}]
execute store result storage wl:ui d.steel int 1 run scoreboard players operation #steel wl.v += #m wl.v
execute store result score #titanium wl.v run clear @s *[minecraft:custom_data~{wl:"titanium"}] 0
execute store result score #m wl.v if items block ~ ~ ~ container.23 *[minecraft:custom_data~{wl:"titanium"}]
execute store result storage wl:ui d.titanium int 1 run scoreboard players operation #titanium wl.v += #m wl.v
data modify storage wl:ui d.c101 set value "gray"
execute if score #propeller wl.v matches 1.. if score #engine wl.v matches 1.. if score #control_panel wl.v matches 1.. if score #chassis wl.v matches 1.. if score #wing wl.v matches 2.. if score #landing_gear wl.v matches 1.. if score #battery wl.v matches 1.. run data modify storage wl:ui d.c101 set value "green"
data modify storage wl:ui d.c102 set value "gray"
execute if score #rotor wl.v matches 1.. if score #turbine wl.v matches 1.. if score #control_panel wl.v matches 1.. if score #chassis wl.v matches 1.. if score #battery wl.v matches 1.. if score #steel wl.v matches 4.. run data modify storage wl:ui d.c102 set value "green"
data modify storage wl:ui d.c103 set value "gray"
execute if score #propeller wl.v matches 2.. if score #engine wl.v matches 2.. if score #control_panel wl.v matches 1.. if score #chassis wl.v matches 3.. if score #wing wl.v matches 4.. if score #landing_gear wl.v matches 2.. if score #battery wl.v matches 2.. if score #steel wl.v matches 6.. if score #titanium wl.v matches 8.. run data modify storage wl:ui d.c103 set value "green"
data modify storage wl:ui d.c104 set value "gray"
execute if score #rotor wl.v matches 2.. if score #turbine wl.v matches 2.. if score #control_panel wl.v matches 1.. if score #chassis wl.v matches 2.. if score #battery wl.v matches 2.. if score #steel wl.v matches 6.. if score #titanium wl.v matches 10.. run data modify storage wl:ui d.c104 set value "green"
function wl:ui/air_bench/list_show with storage wl:ui d
