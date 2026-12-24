execute if score #scrap wl.v matches ..9 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 10
give @s minecraft:music_disc_5[minecraft:consumable={"consume_seconds": 1.6, "animation": "bow", "sound": "minecraft:item.armor.equip_leather", "has_consume_particles": false, "on_consume_effects": [{"type": "minecraft:apply_effects", "effects": [{"id": "minecraft:instant_health", "amplifier": 0, "duration": 1, "show_particles": false}, {"id": "minecraft:regeneration", "amplifier": 1, "duration": 100, "show_particles": false}]}]},minecraft:item_name={"text": "Bandage"},minecraft:item_model="wl:bandage",minecraft:lore=[{"text": "Hold right-click to heal 4 hearts", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "bandage"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable] 2
data modify storage wl:ui t.msg set value "Bought 2 Bandage"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
