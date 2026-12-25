# a powered bench
give @s minecraft:music_disc_5[minecraft:item_name={"text": "Pistol Ammo"},minecraft:item_model="wl:ammo_pistol",minecraft:lore=[{"text": "Pistol and SMG", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "ammo_pistol"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 24
data modify storage wl:ui d.msg set value "Made Pistol Ammo x48"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made Pistol Ammo x48 and kept the materials"
