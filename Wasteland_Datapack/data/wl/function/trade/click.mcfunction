scoreboard players operation #use wl.v = @s wl.use
scoreboard players set @s wl.use 0
execute unless entity @e[type=minecraft:interaction,tag=wl.shop,distance=..7] run return run dialog clear @s
data modify storage wl:ui t.msg set value " "
data modify storage wl:ui t.col set value "gray"
execute if score #use wl.v matches 200..213 if entity @e[type=minecraft:interaction,tag=wl.shop,tag=wl.w_guns,distance=..7] run function wl:trade/buy_guns
execute if score #use wl.v matches 260 if entity @e[type=minecraft:interaction,tag=wl.shop,tag=wl.w_guns,distance=..7] run function wl:trade/page_guns
execute if score #use wl.v matches 214..227 if entity @e[type=minecraft:interaction,tag=wl.shop,tag=wl.w_garage,distance=..7] run function wl:trade/buy_garage
execute if score #use wl.v matches 261 if entity @e[type=minecraft:interaction,tag=wl.shop,tag=wl.w_garage,distance=..7] run function wl:trade/page_garage
execute if score #use wl.v matches 228..237 if entity @e[type=minecraft:interaction,tag=wl.shop,tag=wl.w_doctor,distance=..7] run function wl:trade/buy_doctor
execute if score #use wl.v matches 262 if entity @e[type=minecraft:interaction,tag=wl.shop,tag=wl.w_doctor,distance=..7] run function wl:trade/page_doctor
execute if score #use wl.v matches 300 run function wl:trade/sell
execute if score #use wl.v matches 301 run function wl:trade/sell0
execute if score #use wl.v matches 302 run function wl:trade/sell1
execute if score #use wl.v matches 303 run function wl:trade/sell2
execute if score #use wl.v matches 304 run function wl:trade/sell3
execute if score #use wl.v matches 305 run function wl:trade/sell4
execute if score #use wl.v matches 306 run function wl:trade/sell5
execute if score #use wl.v matches 307 run function wl:trade/sell6
execute if score #use wl.v matches 308 run function wl:trade/sell7
execute if score #use wl.v matches 309 run function wl:trade/sell8
execute if score #use wl.v matches 310 run function wl:trade/sell9
execute if score #use wl.v matches 311 run function wl:trade/sell10
execute if score #use wl.v matches 312 run function wl:trade/sell11
execute if score #use wl.v matches 313 run function wl:trade/sell12
execute if score #use wl.v matches 314 run function wl:trade/sell13
execute if score #use wl.v matches 315 run function wl:trade/sell14
