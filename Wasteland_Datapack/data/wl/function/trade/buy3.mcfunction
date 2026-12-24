execute if score #scrap wl.v matches ..17 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 18
give @s minecraft:music_disc_5[minecraft:item_name={"text": "Rifle Ammo"},minecraft:item_model="wl:ammo_rifle",minecraft:lore=[{"text": "Assault rifle, hunting rifle and LMG", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "ammo_rifle"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 20
data modify storage wl:ui t.msg set value "Bought 20 Rifle Ammo"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
