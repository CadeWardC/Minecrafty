advancement revoke @s only wl:dead_heart
scoreboard players set #points wl.v 80
scoreboard players set #time wl.v 100
function wl:skill/heal
scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.medic
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 1 run give @s minecraft:music_disc_5[minecraft:consumable={"consume_seconds": 1.6, "animation": "bow", "sound": "minecraft:item.armor.equip_leather", "has_consume_particles": false, "on_consume_effects": [{"type": "minecraft:apply_effects", "effects": [{"id": "minecraft:regeneration", "amplifier": 2, "duration": 100, "show_particles": false}]}]},minecraft:item_name={"text": "Dead Heart"},minecraft:item_model="wl:dead_heart",minecraft:lore=[{"text": "Eat it: two more hearts, for good. Bosses have them", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "dead_heart"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
