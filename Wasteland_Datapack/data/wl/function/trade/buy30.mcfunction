execute if score #scrap wl.v matches ..17 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 18
give @s minecraft:music_disc_5[minecraft:consumable={"consume_seconds": 1.2, "animation": "bow", "sound": "minecraft:item.armor.equip_leather", "has_consume_particles": false, "on_consume_effects": [{"type": "minecraft:apply_effects", "effects": [{"id": "minecraft:resistance", "amplifier": 0, "duration": 1200, "show_particles": false}, {"id": "minecraft:absorption", "amplifier": 0, "duration": 1200, "show_particles": false}]}]},minecraft:item_name={"text": "Painkillers"},minecraft:item_model="wl:painkillers",minecraft:lore=[{"text": "You take 20% less damage for a minute", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "painkillers"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable] 1
data modify storage wl:ui t.msg set value "Bought Painkillers"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
