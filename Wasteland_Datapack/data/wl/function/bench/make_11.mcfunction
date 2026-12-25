scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 0 run function wl:bench/pay_11
give @s minecraft:music_disc_5[minecraft:item_name={"text": "Plastic Leggings"},minecraft:item_model="wl:plastic_leggings",minecraft:lore=[{"text": "Light, and tougher than iron. Armor 5", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "plastic_leggings"},minecraft:max_stack_size=1,minecraft:max_damage=320,minecraft:damage=0,minecraft:rarity="common",!minecraft:jukebox_playable,minecraft:equippable={"slot": "legs", "asset_id": "wl:plastic_armor", "equip_sound": "minecraft:item.armor.equip_leather"},minecraft:attribute_modifiers=[{"type": "minecraft:armor", "id": "wl:armor_legs", "amount": 5, "operation": "add_value", "slot": "legs"}]] 1

data modify storage wl:ui d.msg set value "Made Plastic Leggings"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made Plastic Leggings and kept the materials"

scoreboard players set #xp wl.v 8
function wl:skill/gain_mechanics
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
function wl:bench/tab_1
