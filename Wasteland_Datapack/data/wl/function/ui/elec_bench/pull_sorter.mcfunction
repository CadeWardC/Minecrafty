$execute store result score #n wl.v run clear @s *[minecraft:custom_data~{wl:"sorter"}] $(n)
execute if score #n wl.v matches ..0 run return 0
execute if score #m wl.v matches ..0 run item replace block ~ ~ ~ container.10 with minecraft:bat_spawn_egg[minecraft:item_name={"text": "Sorter"},minecraft:item_model="wl:sorter",minecraft:lore=[{"text": "Use an item on one of its 4 sides and it goes out there. Tells 3 items apart. An empty hand picks the side for all the rest. Uses 10 W", "color": "gray", "italic": false}],minecraft:rarity="common",minecraft:custom_data={"wl": "sorter"},minecraft:max_stack_size=64,minecraft:entity_data={"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_sorter"]}]
scoreboard players operation #n wl.v += #m wl.v
function wl:ui/count {c:10}
