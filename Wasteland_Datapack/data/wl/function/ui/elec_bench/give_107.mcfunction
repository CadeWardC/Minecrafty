scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.building
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if entity @s[tag=wl.cur] run item replace entity @s player.cursor with minecraft:music_disc_5[minecraft:item_name={"text": "Power Cable"},minecraft:item_model="wl:cable",minecraft:lore=[{"text": "Tap one machine, then the next. Reaches 16 blocks", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "cable"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 2
execute unless entity @s[tag=wl.cur] run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Power Cable"},minecraft:item_model="wl:cable",minecraft:lore=[{"text": "Tap one machine, then the next. Reaches 16 blocks", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "cable"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 2
execute if score #lucky wl.v matches 1 run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Power Cable"},minecraft:item_model="wl:cable",minecraft:lore=[{"text": "Tap one machine, then the next. Reaches 16 blocks", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "cable"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 2
scoreboard players operation #luck wl.v = #lucky wl.v
scoreboard players set #xp wl.v 2
function wl:skill/gain_building
scoreboard players operation #lucky wl.v = #luck wl.v
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
