# a powered bench
give @s minecraft:music_disc_5[minecraft:item_name={"text": "Shotgun Shells"},minecraft:item_model="wl:ammo_shell",minecraft:lore=[{"text": "Pump and auto shotgun", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "ammo_shell"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 8
data modify storage wl:ui d.msg set value "Made Shotgun Shells x16"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made Shotgun Shells x16 and kept the materials"
