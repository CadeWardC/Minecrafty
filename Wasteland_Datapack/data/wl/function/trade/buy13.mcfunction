execute if score #scrap wl.v matches ..23 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 24
give @s minecraft:bat_spawn_egg[minecraft:item_name={"text": "Land Mine"},minecraft:item_model="wl:mine",minecraft:lore=[{"text": "Blows up once under a zombie. Leaves blocks alone", "color": "gray", "italic": false}],minecraft:rarity="common",minecraft:custom_data={"wl": "mine"},minecraft:max_stack_size=64,minecraft:entity_data={"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_mine"]}] 2
data modify storage wl:ui t.msg set value "Bought 2 Land Mine"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
