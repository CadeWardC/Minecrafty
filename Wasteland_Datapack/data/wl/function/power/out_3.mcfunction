scoreboard players remove @s wl.many 1
execute if score @s wl.many matches ..0 run scoreboard players set @s wl.many 0
summon minecraft:item ~ ~.9 ~ {PickupDelay:5,Motion:[0d,0.1d,0d],Item:{"id": "minecraft:music_disc_stal", "count": 2, "components": {"minecraft:item_name": {"text": "Rubber"}, "minecraft:item_model": "wl:rubber", "minecraft:lore": [{"text": "Keeps the power in the wire", "color": "gray", "italic": false}], "minecraft:custom_data": {"wl": "rubber"}, "minecraft:max_stack_size": 64, "minecraft:rarity": "common", "!minecraft:jukebox_playable": {}}}}
