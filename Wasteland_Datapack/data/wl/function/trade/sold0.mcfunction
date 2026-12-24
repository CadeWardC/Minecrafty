clear @s minecraft:rotten_flesh 8
give @s minecraft:music_disc_relic[minecraft:item_name={"text": "Scrap Metal"},minecraft:item_model="wl:scrap",minecraft:lore=[{"text": "Rusty, but it melts", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "scrap"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 1
data modify storage wl:ui t.msg set value "Sold 8 Rotten Flesh for 1 Scrap Metal"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
