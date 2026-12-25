execute if score #scrap wl.v matches ..47 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 48
give @s minecraft:golden_apple 1
data modify storage wl:ui t.msg set value "Bought Golden Apple"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
