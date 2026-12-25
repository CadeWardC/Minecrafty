advancement revoke @s only wl:made/bench_uranium_rod
execute unless entity @e[type=interaction,tag=wl.b_workbench,distance=..9] run return run function wl:made/bench_uranium_rod_no
scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.building
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 1 run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Fuel Rod"},minecraft:item_model="wl:uranium_rod",minecraft:lore=[{"text": "Runs a Reactor for an hour. Safe to carry", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "uranium_rod"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable] 1
execute if score #lucky wl.v matches 1 run title @s actionbar {"text": "Twice as much", "color": "green"}

scoreboard players set #xp wl.v 24
function wl:skill/gain_building
