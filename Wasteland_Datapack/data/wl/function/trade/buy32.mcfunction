execute if score #scrap wl.v matches ..5 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 6
give @s minecraft:oak_sapling 2
data modify storage wl:ui t.msg set value "Bought 2 Oak Sapling"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
