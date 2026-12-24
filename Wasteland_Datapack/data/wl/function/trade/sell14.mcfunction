execute store result score #n wl.v run clear @s minecraft:emerald 0
execute if score #n wl.v matches 1.. run function wl:trade/sold14
execute if score #n wl.v matches ..0 run data modify storage wl:ui t.msg set value "You need Emerald"
execute if score #n wl.v matches ..0 run data modify storage wl:ui t.col set value "red"
function wl:trade/sell
