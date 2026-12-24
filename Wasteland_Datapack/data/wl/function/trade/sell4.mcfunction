execute store result score #n wl.v run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"battery"}] 0
execute if score #n wl.v matches 1.. run function wl:trade/sold4
execute if score #n wl.v matches ..0 run data modify storage wl:ui t.msg set value "You need Car Battery"
execute if score #n wl.v matches ..0 run data modify storage wl:ui t.col set value "red"
function wl:trade/sell
