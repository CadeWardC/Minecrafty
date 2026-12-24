execute if score #scrap wl.v matches ..23 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 24
give @s minecraft:music_disc_otherside[minecraft:item_name={"text": "Steel Ingot"},minecraft:item_model="wl:steel",minecraft:lore=[{"text": "Guns, cars and walls start here", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "steel"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 4
data modify storage wl:ui t.msg set value "Bought 4 Steel Ingot"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
