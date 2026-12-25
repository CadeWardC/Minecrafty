execute if score #scrap wl.v matches ..69 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 70
give @s minecraft:music_disc_5[minecraft:item_name={"text": "Silencer"},minecraft:item_model="wl:silencer",minecraft:lore=[{"text": "Few zombies hear you. 10% less damage", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "silencer"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable] 1
data modify storage wl:ui t.msg set value "Bought Silencer"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
