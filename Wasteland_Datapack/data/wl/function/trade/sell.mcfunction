execute store result score #scrap wl.v store result storage wl:ui t.scrap int 1 run clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 0
data modify storage wl:ui t.c0 set value "dark_gray"
execute store result score #n wl.v run clear @s minecraft:rotten_flesh 0
execute if score #n wl.v matches 8.. run data modify storage wl:ui t.c0 set value "white"
data modify storage wl:ui t.c1 set value "dark_gray"
execute store result score #n wl.v run clear @s minecraft:music_disc_otherside[minecraft:custom_data~{wl:"steel"}] 0
execute if score #n wl.v matches 4.. run data modify storage wl:ui t.c1 set value "white"
data modify storage wl:ui t.c2 set value "dark_gray"
execute store result score #n wl.v run clear @s minecraft:music_disc_tears[minecraft:custom_data~{wl:"crude_oil"}] 0
execute if score #n wl.v matches 1.. run data modify storage wl:ui t.c2 set value "white"
data modify storage wl:ui t.c3 set value "dark_gray"
execute store result score #n wl.v run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"engine"}] 0
execute if score #n wl.v matches 1.. run data modify storage wl:ui t.c3 set value "white"
data modify storage wl:ui t.c4 set value "dark_gray"
execute store result score #n wl.v run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"battery"}] 0
execute if score #n wl.v matches 1.. run data modify storage wl:ui t.c4 set value "white"
data modify storage wl:ui t.c5 set value "dark_gray"
execute store result score #n wl.v run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"receiver"}] 0
execute if score #n wl.v matches 1.. run data modify storage wl:ui t.c5 set value "white"
data modify storage wl:ui t.c6 set value "dark_gray"
execute store result score #n wl.v run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"lens"}] 0
execute if score #n wl.v matches 1.. run data modify storage wl:ui t.c6 set value "white"
data modify storage wl:ui t.c7 set value "dark_gray"
execute store result score #n wl.v run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"pistol"}] 0
execute if score #n wl.v matches 1.. run data modify storage wl:ui t.c7 set value "white"
data modify storage wl:ui t.c8 set value "dark_gray"
execute store result score #n wl.v run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"pump"}] 0
execute if score #n wl.v matches 1.. run data modify storage wl:ui t.c8 set value "white"
data modify storage wl:ui t.c9 set value "dark_gray"
execute store result score #n wl.v run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"smg"}] 0
execute if score #n wl.v matches 1.. run data modify storage wl:ui t.c9 set value "white"
data modify storage wl:ui t.c10 set value "dark_gray"
execute store result score #n wl.v run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"rifle"}] 0
execute if score #n wl.v matches 1.. run data modify storage wl:ui t.c10 set value "white"
data modify storage wl:ui t.c11 set value "dark_gray"
execute store result score #n wl.v run clear @s minecraft:iron_ingot 0
execute if score #n wl.v matches 4.. run data modify storage wl:ui t.c11 set value "white"
data modify storage wl:ui t.c12 set value "dark_gray"
execute store result score #n wl.v run clear @s minecraft:gold_ingot 0
execute if score #n wl.v matches 2.. run data modify storage wl:ui t.c12 set value "white"
data modify storage wl:ui t.c13 set value "dark_gray"
execute store result score #n wl.v run clear @s minecraft:diamond 0
execute if score #n wl.v matches 1.. run data modify storage wl:ui t.c13 set value "white"
data modify storage wl:ui t.c14 set value "dark_gray"
execute store result score #n wl.v run clear @s minecraft:emerald 0
execute if score #n wl.v matches 1.. run data modify storage wl:ui t.c14 set value "white"
function wl:trade/show_sell with storage wl:ui t
