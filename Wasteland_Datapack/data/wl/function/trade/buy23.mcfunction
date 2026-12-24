execute if score #scrap wl.v matches ..31 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 32
give @s minecraft:music_disc_5[minecraft:consumable={"consume_seconds": 2.8, "animation": "bow", "sound": "minecraft:item.armor.equip_leather", "has_consume_particles": false, "on_consume_effects": [{"type": "minecraft:apply_effects", "effects": [{"id": "minecraft:instant_health", "amplifier": 1, "duration": 1, "show_particles": false}, {"id": "minecraft:regeneration", "amplifier": 1, "duration": 300, "show_particles": false}]}]},minecraft:item_name={"text": "First Aid Kit"},minecraft:item_model="wl:medkit",minecraft:lore=[{"text": "Hold right-click to heal 10 hearts", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "medkit"},minecraft:max_stack_size=4,minecraft:rarity="common",!minecraft:jukebox_playable] 1
data modify storage wl:ui t.msg set value "Bought First Aid Kit"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
