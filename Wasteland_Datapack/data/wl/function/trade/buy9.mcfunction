execute if score #scrap wl.v matches ..23 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 24
give @s minecraft:music_disc_5[minecraft:item_name={"text": "Red Dot Sight"},minecraft:item_model="wl:red_dot",minecraft:lore=[{"text": "Fits every gun", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "red_dot"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable] 1
data modify storage wl:ui t.msg set value "Bought Red Dot Sight"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
