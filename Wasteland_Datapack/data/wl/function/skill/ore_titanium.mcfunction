execute if score #dug wl.v matches ..0 run return 0
execute unless items entity @s weapon.mainhand #wl:pick_2 run return 0
# silk touch gives the block back: nothing for that, or one ore would pay for ever
execute if items entity @s weapon.mainhand *[minecraft:enchantments~[{enchantments:"minecraft:silk_touch"}]] run return 0
scoreboard players remove #dug wl.v 1
scoreboard players set #xp wl.v 6
function wl:skill/gain_digging
scoreboard players set #m wl.v 1
scoreboard players operation #m wl.v *= @s wl.digging
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 1 run give @s minecraft:music_disc_relic[minecraft:item_name={"text": "Scrap Metal"},minecraft:item_model="wl:scrap",minecraft:lore=[{"text": "Rusty, but it melts", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "scrap"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 1
scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.digging
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 1 run give @s minecraft:music_disc_ward[minecraft:item_name={"text": "Raw Titanium"},minecraft:item_model="wl:raw_titanium",minecraft:lore=[{"text": "Deep underground. Smelt into titanium", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "raw_titanium"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 1
function wl:skill/ore_titanium
