scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 0 run function wl:bench/pay_1
give @s minecraft:bat_spawn_egg[minecraft:item_name={"text": "Attachment Bench"},minecraft:item_model="wl:attach_bench",minecraft:lore=[{"text": "Scopes and accessories, and fitting them to your gun", "color": "gray", "italic": false}, {"text": "Place it, then right-click. Sneak and punch to pick it up", "color": "gray", "italic": false}],minecraft:rarity="common",minecraft:custom_data={"wl": "attach_bench"},minecraft:max_stack_size=16,minecraft:entity_data={"id": "minecraft:marker", "Tags": ["wl.place", "wl.b", "wl.b_attach_bench"]}] 1

data modify storage wl:ui d.msg set value "Made Attachment Bench"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made Attachment Bench and kept the materials"

scoreboard players set #xp wl.v 15
function wl:skill/gain_mechanics
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
function wl:bench/tab_0
