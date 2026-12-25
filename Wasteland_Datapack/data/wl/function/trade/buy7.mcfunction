execute if score #scrap wl.v matches ..99 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 100
give @s minecraft:music_disc_5[minecraft:item_name={"text": "SMG"},minecraft:item_model="wl:smg",minecraft:lore=[{"text": "Fast, best up close", "color": "gray", "italic": false}, {"text": "Damage 4   Magazine 50", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "smg", "gun": {"id": "smg", "scope": "none", "ammo": 0, "mz": "none", "rail": "none", "mg": "none", "tr": "none", "ch": "none", "kind": "none"}},minecraft:max_stack_size=1,minecraft:rarity="common",minecraft:use_effects={"can_sprint": true, "speed_multiplier": 1.0},minecraft:consumable={"consume_seconds": 100000, "animation": "none", "has_consume_particles": false},!minecraft:jukebox_playable] 1
data modify storage wl:ui t.msg set value "Bought SMG"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
