execute if score #scrap wl.v matches ..9 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 10
give @s minecraft:music_disc_5[minecraft:item_name={"text": "Shotgun Shells"},minecraft:item_model="wl:ammo_shell",minecraft:lore=[{"text": "Pump and auto shotgun", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "ammo_shell"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 8
data modify storage wl:ui t.msg set value "Bought 8 Shotgun Shells"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
