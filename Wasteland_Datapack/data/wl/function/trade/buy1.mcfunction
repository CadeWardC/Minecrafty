execute if score #scrap wl.v matches ..13 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 14
give @s minecraft:music_disc_5[minecraft:item_name={"text": "Magnum Ammo"},minecraft:item_model="wl:ammo_magnum",minecraft:lore=[{"text": "Magnum", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "ammo_magnum"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 12
data modify storage wl:ui t.msg set value "Bought 12 Magnum Ammo"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
