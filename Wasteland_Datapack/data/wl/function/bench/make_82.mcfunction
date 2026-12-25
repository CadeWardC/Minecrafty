scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 0 run function wl:bench/pay_82
give @s minecraft:music_disc_5[minecraft:item_name={"text": "V8 Engine"},minecraft:item_model="wl:v8",minecraft:lore=[{"text": "For the Muscle Car and the Armored Car", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "v8"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable] 1

data modify storage wl:ui d.msg set value "Made V8 Engine"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made V8 Engine and kept the materials"

scoreboard players set #xp wl.v 16
function wl:skill/gain_mechanics
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
function wl:bench/tab_10
