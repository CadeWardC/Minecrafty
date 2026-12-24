execute store result score #n wl.v run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"pump"}] 0
execute if score #n wl.v matches 1.. run function wl:trade/sold8
execute if score #n wl.v matches ..0 run data modify storage wl:ui t.msg set value "You need Pump Shotgun"
execute if score #n wl.v matches ..0 run data modify storage wl:ui t.col set value "red"
function wl:trade/sell
