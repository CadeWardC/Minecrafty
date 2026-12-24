execute if score #scrap wl.v matches ..7 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 8
give @s minecraft:music_disc_bounce[minecraft:item_name={"text": "Old Tire"},minecraft:item_model="wl:old_tire",minecraft:lore=[{"text": "Smelt into rubber", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "old_tire"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 2
data modify storage wl:ui t.msg set value "Bought 2 Old Tire"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
