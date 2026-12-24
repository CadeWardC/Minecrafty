execute store result score #n wl.v run clear @s minecraft:rotten_flesh 0
execute if score #n wl.v matches 8.. run function wl:trade/sold0
execute if score #n wl.v matches ..7 run data modify storage wl:ui t.msg set value "You need 8 Rotten Flesh"
execute if score #n wl.v matches ..7 run data modify storage wl:ui t.col set value "red"
function wl:trade/sell
