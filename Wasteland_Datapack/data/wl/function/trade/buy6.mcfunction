execute if score #scrap wl.v matches ..89 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 90
give @s minecraft:music_disc_5[minecraft:item_name={"text": "Pump Shotgun"},minecraft:item_model="wl:pump",minecraft:lore=[{"text": "8 pellets a shell", "color": "gray", "italic": false}, {"text": "Damage 4 x8   Magazine 8", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "pump", "gun": {"id": "pump", "scope": "none", "ammo": 0, "mz": "none", "rail": "none", "mg": "none", "tr": "none", "ch": "none", "kind": "none"}},minecraft:max_stack_size=1,minecraft:rarity="common",minecraft:use_effects={"can_sprint": true, "speed_multiplier": 1.0},minecraft:consumable={"consume_seconds": 100000, "animation": "none", "has_consume_particles": false},!minecraft:jukebox_playable] 1
data modify storage wl:ui t.msg set value "Bought Pump Shotgun"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
