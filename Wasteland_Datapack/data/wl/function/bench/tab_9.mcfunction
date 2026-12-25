function wl:bench/count_9
data modify storage wl:ui d.c53 set value "dark_gray"
execute if score #engine wl.v matches 1.. if score #wheel wl.v matches 2.. if score #battery wl.v matches 1.. if score #steel wl.v matches 3.. run data modify storage wl:ui d.c53 set value "white"
data modify storage wl:ui d.c54 set value "dark_gray"
execute if score #chassis wl.v matches 1.. if score #engine wl.v matches 1.. if score #wheel wl.v matches 4.. if score #battery wl.v matches 1.. if score #steel wl.v matches 4.. run data modify storage wl:ui d.c54 set value "white"
data modify storage wl:ui d.c55 set value "dark_gray"
execute if score #chassis wl.v matches 1.. if score #v8 wl.v matches 1.. if score #gearbox wl.v matches 1.. if score #suspension wl.v matches 1.. if score #wheel wl.v matches 4.. if score #battery wl.v matches 1.. if score #steel wl.v matches 4.. run data modify storage wl:ui d.c55 set value "white"
data modify storage wl:ui d.c56 set value "dark_gray"
execute if score #chassis wl.v matches 2.. if score #engine wl.v matches 2.. if score #gearbox wl.v matches 1.. if score #suspension wl.v matches 1.. if score #wheel wl.v matches 4.. if score #battery wl.v matches 1.. if score #steel wl.v matches 8.. run data modify storage wl:ui d.c56 set value "white"
data modify storage wl:ui d.c57 set value "dark_gray"
execute if score #chassis wl.v matches 2.. if score #engine wl.v matches 1.. if score #gearbox wl.v matches 1.. if score #suspension wl.v matches 1.. if score #wheel wl.v matches 4.. if score #battery wl.v matches 1.. if score #steel wl.v matches 12.. run data modify storage wl:ui d.c57 set value "white"
data modify storage wl:ui d.c58 set value "dark_gray"
execute if score #chassis wl.v matches 3.. if score #v8 wl.v matches 2.. if score #gearbox wl.v matches 2.. if score #suspension wl.v matches 2.. if score #wheel wl.v matches 6.. if score #battery wl.v matches 2.. if score #steel wl.v matches 26.. run data modify storage wl:ui d.c58 set value "white"
function wl:bench/show_9 with storage wl:ui d
