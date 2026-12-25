function wl:bench/count_12
data modify storage wl:ui d.c78 set value "dark_gray"
execute if score #chassis wl.v matches 1.. if score #engine wl.v matches 1.. if score #propeller wl.v matches 1.. if score #wing wl.v matches 2.. if score #control_panel wl.v matches 1.. if score #landing_gear wl.v matches 1.. if score #battery wl.v matches 1.. run data modify storage wl:ui d.c78 set value "white"
data modify storage wl:ui d.c79 set value "dark_gray"
execute if score #chassis wl.v matches 1.. if score #turbine wl.v matches 1.. if score #rotor wl.v matches 1.. if score #control_panel wl.v matches 1.. if score #battery wl.v matches 1.. if score #steel wl.v matches 4.. run data modify storage wl:ui d.c79 set value "white"
data modify storage wl:ui d.c80 set value "dark_gray"
execute if score #chassis wl.v matches 3.. if score #engine wl.v matches 2.. if score #propeller wl.v matches 2.. if score #wing wl.v matches 4.. if score #control_panel wl.v matches 1.. if score #landing_gear wl.v matches 2.. if score #battery wl.v matches 2.. if score #titanium wl.v matches 8.. if score #steel wl.v matches 6.. run data modify storage wl:ui d.c80 set value "white"
data modify storage wl:ui d.c81 set value "dark_gray"
execute if score #chassis wl.v matches 2.. if score #turbine wl.v matches 2.. if score #rotor wl.v matches 2.. if score #control_panel wl.v matches 1.. if score #battery wl.v matches 2.. if score #titanium wl.v matches 10.. if score #steel wl.v matches 6.. run data modify storage wl:ui d.c81 set value "white"
function wl:bench/show_12 with storage wl:ui d
