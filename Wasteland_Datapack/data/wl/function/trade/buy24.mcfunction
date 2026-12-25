execute if score #scrap wl.v matches ..25 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 26
give @s minecraft:music_disc_5[minecraft:item_name={"text": "Circuit Board"},minecraft:item_model="wl:circuit",minecraft:lore=[{"text": "The brain of a machine", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "circuit"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 1
data modify storage wl:ui t.msg set value "Bought Circuit Board"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
