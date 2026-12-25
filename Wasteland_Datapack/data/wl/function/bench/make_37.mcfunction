scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 0 run function wl:bench/pay_37
give @s minecraft:music_disc_5[minecraft:item_name={"text": "Assault Rifle"},minecraft:item_model="wl:rifle",minecraft:lore=[{"text": "Good at everything", "color": "gray", "italic": false}, {"text": "Damage 7   Magazine 40", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "rifle", "gun": {"id": "rifle", "scope": "none", "ammo": 0, "mz": "none", "rail": "none", "mg": "none", "tr": "none", "ch": "none", "kind": "none"}},minecraft:max_stack_size=1,minecraft:rarity="common",minecraft:use_effects={"can_sprint": true, "speed_multiplier": 1.0},minecraft:consumable={"consume_seconds": 100000, "animation": "none", "has_consume_particles": false},!minecraft:jukebox_playable] 1

data modify storage wl:ui d.msg set value "Made Assault Rifle"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made Assault Rifle and kept the materials"

scoreboard players set #xp wl.v 36
function wl:skill/gain_mechanics
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
function wl:bench/tab_4
