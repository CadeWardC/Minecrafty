tag @s add wl.typed
tag @s add wl.screamer
attribute @s minecraft:max_health base set 16
attribute @s minecraft:movement_speed base set 0.25
attribute @s minecraft:attack_damage base set 2
attribute @s minecraft:scale base set 1.05
scoreboard players set @s wl.dig 1
data merge entity @s {"DeathLootTable": "wl:entities/screamer", "equipment": {"head": {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": "head", "asset_id": "wl:screamer", "damage_on_hurt": false}, "!minecraft:jukebox_playable": {}}}, "chest": {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": "chest", "asset_id": "wl:screamer", "damage_on_hurt": false}, "!minecraft:jukebox_playable": {}}}, "legs": {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": "legs", "asset_id": "wl:screamer", "damage_on_hurt": false}, "!minecraft:jukebox_playable": {}}}}, "drop_chances": {"head": 0.0, "chest": 0.0, "legs": 0.0},Health:16f,CanPickUpLoot:0b,CanBreakDoors:0b}
