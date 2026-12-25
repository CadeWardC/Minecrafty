scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 0 run function wl:bench/pay_134
give @s minecraft:music_disc_5[minecraft:item_name={"text": "Pipe Bomb"},minecraft:item_model="wl:pipe_bomb",minecraft:lore=[{"text": "It lands, beeps, zombies run to it, then it blows up", "color": "gray", "italic": false}],minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable,minecraft:custom_data={"wl": "pipe_bomb", "bomb": "pipe_bomb"},minecraft:consumable={"consume_seconds": 100000, "animation": "none", "has_consume_particles": false},minecraft:use_effects={"can_sprint": true, "speed_multiplier": 1.0}] 2
data modify storage wl:ui d.msg set value "Made Pipe Bomb x2"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made Pipe Bomb x2 and kept the materials"
scoreboard players set #xp wl.v 9
function wl:skill/gain_mechanics
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
function wl:bench/tab_chem
