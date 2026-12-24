execute if score #scrap wl.v matches ..19 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 20
give @s minecraft:bat_spawn_egg[minecraft:item_name={"text": "Steel Barricade"},minecraft:item_model="wl:barricade_steel",minecraft:lore=[{"text": "Four times as tough as wood", "color": "gray", "italic": false}],minecraft:rarity="common",minecraft:custom_data={"wl": "barricade_steel"},minecraft:max_stack_size=64,minecraft:entity_data={"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_barricade_steel"]}] 2
data modify storage wl:ui t.msg set value "Bought 2 Steel Barricade"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
