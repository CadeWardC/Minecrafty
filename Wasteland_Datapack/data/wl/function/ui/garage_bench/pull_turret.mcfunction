$execute store result score #n wl.v run clear @s *[minecraft:custom_data~{wl:"turret"}] $(n)
execute if score #n wl.v matches ..0 run return 0
execute if score #m wl.v matches ..0 run item replace block ~ ~ ~ container.5 with minecraft:bat_spawn_egg[minecraft:item_name={"text": "Auto Turret"},minecraft:item_model="wl:turret_item",minecraft:lore=[{"text": "Shoots zombies. Needs 20 W: run a cable to it. Open it and put in Pistol Ammo", "color": "gray", "italic": false}],minecraft:rarity="common",minecraft:custom_data={"wl": "turret"},minecraft:max_stack_size=16,minecraft:entity_data={"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_turret"]}]
scoreboard players operation #n wl.v += #m wl.v
function wl:ui/count {c:5}
