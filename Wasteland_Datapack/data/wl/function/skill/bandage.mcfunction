advancement revoke @s only wl:bandage
scoreboard players set #points wl.v 80
scoreboard players set #time wl.v 100
function wl:skill/heal
scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.medic
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 1 run give @s minecraft:music_disc_5[minecraft:consumable={"consume_seconds": 1.6, "animation": "bow", "sound": "minecraft:item.armor.equip_leather", "has_consume_particles": false, "on_consume_effects": [{"type": "minecraft:apply_effects", "effects": [{"id": "minecraft:instant_health", "amplifier": 0, "duration": 1, "show_particles": false}, {"id": "minecraft:regeneration", "amplifier": 1, "duration": 100, "show_particles": false}]}]},minecraft:item_name={"text": "Bandage"},minecraft:item_model="wl:bandage",minecraft:lore=[{"text": "Hold right-click to heal 4 hearts", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "bandage"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
