tag @s add wl.typed
tag @s add wl.bomber
attribute @s minecraft:max_health base set 12
attribute @s minecraft:movement_speed base set 0.27
attribute @s minecraft:attack_damage base set 2
attribute @s minecraft:scale base set 1.15
scoreboard players set @s wl.dig 1
data merge entity @s {"DeathLootTable": "wl:entities/bomber", "equipment": {"head": {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": "head", "asset_id": "wl:bomber", "damage_on_hurt": false}, "!minecraft:jukebox_playable": {}}}, "chest": {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": "chest", "asset_id": "wl:bomber", "damage_on_hurt": false}, "!minecraft:jukebox_playable": {}}}, "legs": {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": "legs", "asset_id": "wl:bomber", "damage_on_hurt": false}, "!minecraft:jukebox_playable": {}}}}, "drop_chances": {"head": 0.0, "chest": 0.0, "legs": 0.0},Health:12f,CanPickUpLoot:0b,CanBreakDoors:0b}
execute at @s run summon minecraft:item_display ~ ~ ~ {Tags:["wl.fusebox","wl.new"]}
execute at @s run ride @e[type=minecraft:item_display,tag=wl.new,distance=..1,limit=1] mount @s
execute at @s run tag @e[type=minecraft:item_display,tag=wl.new,distance=..4] remove wl.new
