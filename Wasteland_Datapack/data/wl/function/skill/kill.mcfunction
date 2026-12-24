scoreboard players set #xp wl.v 8
execute if score #night wl.v matches 1 run scoreboard players set #xp wl.v 16
function wl:skill/gain_scavenging
scoreboard players set #m wl.v 10
scoreboard players operation #m wl.v *= @s wl.scavenging
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 1 run give @s minecraft:music_disc_relic[minecraft:item_name={"text": "Scrap Metal"},minecraft:item_model="wl:scrap",minecraft:lore=[{"text": "Rusty, but it melts", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "scrap"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 1
scoreboard players set #m wl.v 3
scoreboard players operation #m wl.v *= @s wl.scavenging
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 1 run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Pistol Ammo"},minecraft:item_model="wl:ammo_pistol",minecraft:lore=[{"text": "Pistol and SMG", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "ammo_pistol"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 9
