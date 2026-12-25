execute if score #scrap wl.v matches ..11 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 12
give @s minecraft:music_disc_5[minecraft:item_name={"text": "Power Cable"},minecraft:item_model="wl:cable",minecraft:lore=[{"text": "Tap one machine, then the next. Reaches 16 blocks", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "cable"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 2
data modify storage wl:ui t.msg set value "Bought 2 Power Cable"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
