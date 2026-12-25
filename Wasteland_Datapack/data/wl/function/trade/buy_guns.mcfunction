execute store result score #scrap wl.v store result storage wl:ui t.scrap int 1 run clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 0
execute if score #use wl.v matches 200 run function wl:trade/buy0
execute if score #use wl.v matches 201 run function wl:trade/buy1
execute if score #use wl.v matches 202 run function wl:trade/buy2
execute if score #use wl.v matches 203 run function wl:trade/buy3
execute if score #use wl.v matches 204 run function wl:trade/buy4
execute if score #use wl.v matches 205 run function wl:trade/buy5
execute if score #use wl.v matches 206 run function wl:trade/buy6
execute if score #use wl.v matches 207 run function wl:trade/buy7
execute if score #use wl.v matches 208 run function wl:trade/buy8
execute if score #use wl.v matches 209 run function wl:trade/buy9
execute if score #use wl.v matches 210 run function wl:trade/buy10
execute if score #use wl.v matches 211 run function wl:trade/buy11
execute if score #use wl.v matches 212 run function wl:trade/buy12
execute if score #use wl.v matches 213 run function wl:trade/buy13
function wl:trade/page_guns
