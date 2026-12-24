execute store result score #n wl.v run clear @s minecraft:iron_ingot 0
execute if score #n wl.v matches 4.. run function wl:trade/sold11
execute if score #n wl.v matches ..3 run data modify storage wl:ui t.msg set value "You need 4 Iron Ingot"
execute if score #n wl.v matches ..3 run data modify storage wl:ui t.col set value "red"
function wl:trade/sell
