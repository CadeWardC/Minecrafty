execute store result score #n wl.v run clear @s minecraft:diamond 0
execute if score #n wl.v matches 1.. run function wl:trade/sold13
execute if score #n wl.v matches ..0 run data modify storage wl:ui t.msg set value "You need Diamond"
execute if score #n wl.v matches ..0 run data modify storage wl:ui t.col set value "red"
function wl:trade/sell
