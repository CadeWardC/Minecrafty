summon minecraft:item ~ ~ ~ {PickupDelay:5,Item:{"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:item_name": {"text": "Power Cable"}, "minecraft:item_model": "wl:cable", "minecraft:lore": [{"text": "Tap one machine, then the next. Reaches 16 blocks", "color": "gray", "italic": false}], "minecraft:custom_data": {"wl": "cable"}, "minecraft:max_stack_size": 64, "minecraft:rarity": "common", "!minecraft:jukebox_playable": {}}}}
scoreboard players operation #cid wl.v = @s wl.id
function wl:power/cut
