execute store result score #n wl.v run clear @s minecraft:music_disc_tears[minecraft:custom_data~{wl:"crude_oil"}] 0
execute if score #n wl.v matches 1.. run function wl:trade/sold2
execute if score #n wl.v matches ..0 run data modify storage wl:ui t.msg set value "You need Can of Crude Oil"
execute if score #n wl.v matches ..0 run data modify storage wl:ui t.col set value "red"
function wl:trade/sell
