tag @s add wl.typed
tag @s add wl.riot
attribute @s minecraft:max_health base set 34
attribute @s minecraft:movement_speed base set 0.22
attribute @s minecraft:attack_damage base set 4
attribute @s minecraft:scale base set 1.05
scoreboard players set @s wl.dig 2
tag @s add wl.hard
data merge entity @s {"DeathLootTable": "wl:entities/riot", "equipment": {"head": {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": "head", "asset_id": "wl:riot", "damage_on_hurt": false}, "!minecraft:jukebox_playable": {}}}, "chest": {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": "chest", "asset_id": "wl:riot", "damage_on_hurt": false}, "!minecraft:jukebox_playable": {}}}, "legs": {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": "legs", "asset_id": "wl:riot", "damage_on_hurt": false}, "!minecraft:jukebox_playable": {}}}, "mainhand": {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:item_model": "wl:riot_shield"}}}, "drop_chances": {"head": 0.0, "chest": 0.0, "legs": 0.0, "mainhand": 0.0},Health:34f,CanPickUpLoot:0b,CanBreakDoors:0b}
