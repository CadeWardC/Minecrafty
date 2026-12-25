# a powered bench
give @s minecraft:music_disc_5[minecraft:item_name={"text": "Rifle Ammo"},minecraft:item_model="wl:ammo_rifle",minecraft:lore=[{"text": "Assault rifle, hunting rifle and LMG", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "ammo_rifle"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 20
data modify storage wl:ui d.msg set value "Made Rifle Ammo x40"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made Rifle Ammo x40 and kept the materials"
