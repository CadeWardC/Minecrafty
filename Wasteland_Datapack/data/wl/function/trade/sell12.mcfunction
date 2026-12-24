execute store result score #n wl.v run clear @s minecraft:gold_ingot 0
execute if score #n wl.v matches 2.. run function wl:trade/sold12
execute if score #n wl.v matches ..1 run data modify storage wl:ui t.msg set value "You need 2 Gold Ingot"
execute if score #n wl.v matches ..1 run data modify storage wl:ui t.col set value "red"
function wl:trade/sell
