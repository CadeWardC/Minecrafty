scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 0 run function wl:bench/pay_114
give @s minecraft:music_disc_5[minecraft:consumable={"consume_seconds": 0.8, "animation": "bow", "sound": "minecraft:item.armor.equip_leather", "has_consume_particles": false, "on_consume_effects": [{"type": "minecraft:apply_effects", "effects": [{"id": "minecraft:speed", "amplifier": 2, "duration": 600, "show_particles": false}, {"id": "minecraft:jump_boost", "amplifier": 0, "duration": 600, "show_particles": false}]}]},minecraft:item_name={"text": "Adrenaline"},minecraft:item_model="wl:adrenaline",minecraft:lore=[{"text": "Much faster for 30 seconds", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "adrenaline"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable] 1

data modify storage wl:ui d.msg set value "Made Adrenaline"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made Adrenaline and kept the materials"

scoreboard players set #xp wl.v 4
function wl:skill/gain_mechanics
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
function wl:bench/tab_17
