scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 0 run function wl:bench/pay_113
give @s minecraft:music_disc_5[minecraft:consumable={"consume_seconds": 1.2, "animation": "bow", "sound": "minecraft:item.armor.equip_leather", "has_consume_particles": false, "on_consume_effects": [{"type": "minecraft:apply_effects", "effects": [{"id": "minecraft:resistance", "amplifier": 0, "duration": 1200, "show_particles": false}, {"id": "minecraft:absorption", "amplifier": 0, "duration": 1200, "show_particles": false}]}]},minecraft:item_name={"text": "Painkillers"},minecraft:item_model="wl:painkillers",minecraft:lore=[{"text": "You take 20% less damage for a minute", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "painkillers"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable] 2

data modify storage wl:ui d.msg set value "Made Painkillers x2"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made Painkillers x2 and kept the materials"

scoreboard players set #xp wl.v 2
function wl:skill/gain_mechanics
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
function wl:bench/tab_17
