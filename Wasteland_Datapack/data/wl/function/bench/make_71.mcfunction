scoreboard players set #m wl.v 10
scoreboard players operation #m wl.v *= @s wl.scavenging
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
function wl:bench/pay_71
give @s minecraft:music_disc_relic[minecraft:item_name={"text": "Scrap Metal"},minecraft:item_model="wl:scrap",minecraft:lore=[{"text": "Rusty, but it melts", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "scrap"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 4
execute if score #lucky wl.v matches 1 run give @s minecraft:music_disc_relic[minecraft:item_name={"text": "Scrap Metal"},minecraft:item_model="wl:scrap",minecraft:lore=[{"text": "Rusty, but it melts", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "scrap"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 4
data modify storage wl:ui d.msg set value "Made Scrap Metal x4"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made Scrap Metal x8, twice as much"

scoreboard players set #xp wl.v 8
function wl:skill/gain_scavenging
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
function wl:bench/tab_10
