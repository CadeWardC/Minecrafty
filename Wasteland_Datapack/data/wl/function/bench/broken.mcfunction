kill @e[type=item,distance=..2,limit=1,sort=nearest,nbt={Item:{id:"minecraft:jukebox"}}]
kill @e[type=item_display,tag=wl.bench_model,distance=..1.5,limit=1,sort=nearest]
summon minecraft:item ~ ~.4 ~ {PickupDelay:5,Item:{"id": "minecraft:bat_spawn_egg", "count": 1, "components": {"minecraft:item_name": {"text": "Gunsmithing Bench"}, "minecraft:item_model": "wl:gun_bench", "minecraft:lore": [{"text": "Place it, then right-click. Sneak and punch to pick it up", "color": "gray", "italic": false}], "minecraft:rarity": "common", "minecraft:custom_data": {"wl": "gun_bench"}, "minecraft:max_stack_size": 16, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.place"]}}}}
playsound minecraft:block.anvil.break block @a ~ ~ ~ .5 1.4
kill @s
