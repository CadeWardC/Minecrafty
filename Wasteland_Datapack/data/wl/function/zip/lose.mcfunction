summon minecraft:item ~ ~ ~ {PickupDelay:5,Item:{"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:item_name": {"text": "Zip Line"}, "minecraft:item_model": "wl:zip_line", "minecraft:lore": [{"text": "Tap two Power Poles, up to 48 blocks apart. Ride it with an empty hand", "color": "gray", "italic": false}], "minecraft:custom_data": {"wl": "zip_line"}, "minecraft:max_stack_size": 16, "minecraft:rarity": "common", "!minecraft:jukebox_playable": {}}}}
scoreboard players operation #cid wl.v = @s wl.id
function wl:zip/cut
