scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if entity @s[tag=wl.cur] run item replace entity @s player.cursor with minecraft:music_disc_5[minecraft:item_name={"text": "Auto Shotgun"},minecraft:item_model="wl:auto_shotgun",minecraft:lore=[{"text": "As fast as you can click", "color": "gray", "italic": false}, {"text": "Damage 3 x8   Magazine 10", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "auto_shotgun", "gun": {"id": "auto_shotgun", "scope": "none", "ammo": 0, "mz": "none", "rail": "none", "mg": "none", "tr": "none", "ch": "none", "kind": "none"}},minecraft:max_stack_size=1,minecraft:rarity="common",minecraft:use_effects={"can_sprint": true, "speed_multiplier": 1.0},minecraft:consumable={"consume_seconds": 100000, "animation": "none", "has_consume_particles": false},!minecraft:jukebox_playable] 1
execute unless entity @s[tag=wl.cur] run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Auto Shotgun"},minecraft:item_model="wl:auto_shotgun",minecraft:lore=[{"text": "As fast as you can click", "color": "gray", "italic": false}, {"text": "Damage 3 x8   Magazine 10", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "auto_shotgun", "gun": {"id": "auto_shotgun", "scope": "none", "ammo": 0, "mz": "none", "rail": "none", "mg": "none", "tr": "none", "ch": "none", "kind": "none"}},minecraft:max_stack_size=1,minecraft:rarity="common",minecraft:use_effects={"can_sprint": true, "speed_multiplier": 1.0},minecraft:consumable={"consume_seconds": 100000, "animation": "none", "has_consume_particles": false},!minecraft:jukebox_playable] 1
execute if score #lucky wl.v matches 1 run title @s actionbar {"text": "You kept the materials", "color": "green"}
scoreboard players operation #luck wl.v = #lucky wl.v
scoreboard players set #xp wl.v 35
function wl:skill/gain_mechanics
scoreboard players operation #lucky wl.v = #luck wl.v
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
