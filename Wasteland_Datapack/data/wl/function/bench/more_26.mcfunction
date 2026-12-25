# a powered bench
give @s minecraft:music_disc_5[minecraft:item_name={"text": "Magnum Ammo"},minecraft:item_model="wl:ammo_magnum",minecraft:lore=[{"text": "Magnum", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "ammo_magnum"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 12
data modify storage wl:ui d.msg set value "Made Magnum Ammo x24"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made Magnum Ammo x24 and kept the materials"
