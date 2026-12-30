data merge entity @s {"DeathLootTable": "minecraft:empty", "equipment": {"head": {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": "head", "asset_id": "wl:jugger", "damage_on_hurt": false}, "!minecraft:jukebox_playable": {}}}, "chest": {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": "chest", "asset_id": "wl:jugger", "damage_on_hurt": false}, "!minecraft:jukebox_playable": {}}}, "legs": {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": "legs", "asset_id": "wl:jugger", "damage_on_hurt": false}, "!minecraft:jukebox_playable": {}}}}, "drop_chances": {"head": 0.0, "chest": 0.0, "legs": 0.0}, "IsBaby": false, "CanPickUpLoot": false, "CanBreakDoors": false}
scoreboard players set #hp wl.v 600
scoreboard players set #dmg wl.v 130
scoreboard players set #souls wl.v 10
attribute @s minecraft:movement_speed base set 0.21
attribute @s minecraft:scale base set 2.2
attribute @s minecraft:step_height base set 1.6
attribute @s minecraft:knockback_resistance base set 1
attribute @s minecraft:attack_knockback base set 1.5
attribute @s minecraft:follow_range base set 64
scoreboard players set @s wl.dig 20
scoreboard players set @s wl.mv 0
scoreboard players set @s wl.pw 6
data modify storage wl:boss n set value {name:{"text": "The Juggernaut", "color": "red", "bold": true},t0:{text:""},t1:{text:""},t2:{text:""}}
function wl:boss/rank
