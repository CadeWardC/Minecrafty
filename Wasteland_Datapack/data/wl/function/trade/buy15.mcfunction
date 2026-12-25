execute if score #scrap wl.v matches ..15 run return run function wl:trade/poor
clear @s minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] 16
give @s minecraft:music_disc_5[minecraft:consumable={"consume_seconds": 1, "animation": "none", "sound": "minecraft:block.anvil.hit", "has_consume_particles": false},minecraft:item_name={"text": "Repair Kit"},minecraft:item_model="wl:repair_kit",minecraft:lore=[{"text": "Repairs barricades, machines and vehicles", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "repair_kit"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable] 1
data modify storage wl:ui t.msg set value "Bought Repair Kit"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
