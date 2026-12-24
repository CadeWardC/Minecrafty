execute if score #scrap wl.v matches ..19 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 20
give @s minecraft:water_bucket 1
data modify storage wl:ui t.msg set value "Bought Water Bucket"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
