scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 0 run function wl:bench/pay_19
give @s minecraft:music_disc_5[minecraft:item_name={"text": "Hazard Leggings"},minecraft:item_model="wl:hazard_leggings",minecraft:lore=[{"text": "All four pieces keep radiation out. Armor 3", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "hazard_leggings"},minecraft:max_stack_size=1,minecraft:max_damage=190,minecraft:damage=0,minecraft:rarity="common",!minecraft:jukebox_playable,minecraft:equippable={"slot": "legs", "asset_id": "wl:hazard_armor", "equip_sound": "minecraft:item.armor.equip_leather"},minecraft:attribute_modifiers=[{"type": "minecraft:armor", "id": "wl:armor_legs", "amount": 3, "operation": "add_value", "slot": "legs"}]] 1

data modify storage wl:ui d.msg set value "Made Hazard Leggings"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made Hazard Leggings and kept the materials"

scoreboard players set #xp wl.v 4
function wl:skill/gain_mechanics
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
function wl:bench/tab_1
