execute store result score #n wl.v run clear @s minecraft:music_disc_otherside[minecraft:custom_data~{wl:"steel"}] 0
execute if score #n wl.v matches 4.. run function wl:trade/sold1
execute if score #n wl.v matches ..3 run data modify storage wl:ui t.msg set value "You need 4 Steel Ingot"
execute if score #n wl.v matches ..3 run data modify storage wl:ui t.col set value "red"
function wl:trade/sell
