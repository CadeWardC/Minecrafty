tag @s add wl.typed
tag @s add wl.tank
attribute @s minecraft:max_health base set 200
attribute @s minecraft:movement_speed base set 0.25
attribute @s minecraft:attack_damage base set 12
attribute @s minecraft:scale base set 1.6
scoreboard players set @s wl.dig 8
attribute @s minecraft:knockback_resistance base set 1
attribute @s minecraft:attack_knockback base set 1.5
attribute @s minecraft:step_height base set 1.1
playsound wl:roar hostile @a ~ ~ ~ 3
tag @s add wl.hard
data merge entity @s {"DeathLootTable": "wl:entities/tank", "equipment": {"head": {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": "head", "asset_id": "wl:tank", "damage_on_hurt": false}, "!minecraft:jukebox_playable": {}}}, "chest": {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": "chest", "asset_id": "wl:tank", "damage_on_hurt": false}, "!minecraft:jukebox_playable": {}}}, "legs": {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": "legs", "asset_id": "wl:tank", "damage_on_hurt": false}, "!minecraft:jukebox_playable": {}}}}, "drop_chances": {"head": 0.0, "chest": 0.0, "legs": 0.0},Health:200f,CanPickUpLoot:0b,CanBreakDoors:0b}
