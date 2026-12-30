advancement revoke @s only wl:heart
execute if score @s wl.hearts matches 5.. run give @s minecraft:music_disc_5[minecraft:consumable={"consume_seconds": 1.6, "animation": "bow", "sound": "minecraft:item.armor.equip_leather", "has_consume_particles": false, "on_consume_effects": [{"type": "minecraft:apply_effects", "effects": [{"id": "minecraft:regeneration", "amplifier": 2, "duration": 100, "show_particles": false}]}]},minecraft:item_name={"text": "Dead Heart"},minecraft:item_model="wl:dead_heart",minecraft:lore=[{"text": "Eat it: two more hearts, for good. Bosses have them", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "dead_heart"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
execute if score @s wl.hearts matches 5.. run return run title @s actionbar {"text": "Your body takes no more than 5", "color": "yellow"}
scoreboard players add @s wl.hearts 1
function wl:boss/hearts
effect give @s minecraft:instant_health 1 3 true
playsound minecraft:entity.warden.heartbeat player @a ~ ~ ~ 2 1
title @s actionbar {"text": "Two more hearts, for good", "color": "red"}
