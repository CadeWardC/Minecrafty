execute if score #scrap wl.v matches ..25 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 26
give @s minecraft:music_disc_5[minecraft:consumable={"consume_seconds": 0.8, "animation": "bow", "sound": "minecraft:item.armor.equip_leather", "has_consume_particles": false, "on_consume_effects": [{"type": "minecraft:apply_effects", "effects": [{"id": "minecraft:speed", "amplifier": 2, "duration": 600, "show_particles": false}, {"id": "minecraft:jump_boost", "amplifier": 0, "duration": 600, "show_particles": false}]}]},minecraft:item_name={"text": "Adrenaline"},minecraft:item_model="wl:adrenaline",minecraft:lore=[{"text": "Much faster for 30 seconds", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "adrenaline"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable] 1
data modify storage wl:ui t.msg set value "Bought Adrenaline"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
