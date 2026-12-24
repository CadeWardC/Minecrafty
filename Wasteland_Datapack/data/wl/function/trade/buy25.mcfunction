execute if score #scrap wl.v matches ..8 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 9
give @s minecraft:cooked_beef 3
data modify storage wl:ui t.msg set value "Bought 3 Steak"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
