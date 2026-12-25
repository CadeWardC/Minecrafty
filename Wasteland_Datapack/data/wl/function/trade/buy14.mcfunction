execute if score #scrap wl.v matches ..13 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 14
give @s minecraft:music_disc_5[minecraft:item_name={"text": "Fuel Can"},minecraft:item_model="wl:fuel_can",minecraft:lore=[{"text": "Fuel for vehicles", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "fuel_can"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable] 1
data modify storage wl:ui t.msg set value "Bought Fuel Can"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
