execute if score #scrap wl.v matches ..109 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 110
give @s minecraft:bat_spawn_egg[minecraft:item_name={"text": "Fuel Generator"},minecraft:item_model="wl:generator",minecraft:lore=[{"text": "Makes 100 W. Loud. Use a Fuel Can on it, tap it to start", "color": "gray", "italic": false}],minecraft:rarity="common",minecraft:custom_data={"wl": "generator"},minecraft:max_stack_size=64,minecraft:entity_data={"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_generator"]}] 1
data modify storage wl:ui t.msg set value "Bought Fuel Generator"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
