execute if score #scrap wl.v matches ..127 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 128
give @s minecraft:bat_spawn_egg[minecraft:item_name={"text": "Dirt Bike"},minecraft:item_model="wl:bike_item",minecraft:lore=[{"text": "2 seats, quickest and thirsts for little", "color": "gray", "italic": false}, {"text": "Place it, fill it with a Fuel Can, right-click to get in", "color": "gray", "italic": false}],minecraft:rarity="common",minecraft:custom_data={"wl": "bike"},minecraft:max_stack_size=1,minecraft:entity_data={"id": "minecraft:marker", "Tags": ["wl.put_car", "wl.k_bike"], "data": {"hp": 80, "fuel": 0}}] 1
data modify storage wl:ui t.msg set value "Bought Dirt Bike"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
