execute if score #scrap wl.v matches ..4 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 5
give @s minecraft:torch 16
data modify storage wl:ui t.msg set value "Bought 16 Torch"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
