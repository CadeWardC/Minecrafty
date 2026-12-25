advancement revoke @s only wl:made/bench_ammo_rocket
execute unless entity @e[type=interaction,tag=wl.b_workbench,distance=..9] run return run function wl:made/bench_ammo_rocket_no
scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 1 run function wl:made/bench_ammo_rocket_back
execute if score #lucky wl.v matches 1 run title @s actionbar {"text": "You kept the materials", "color": "green"}
execute if entity @e[type=item_display,tag=wl.d_power_bench,tag=wl.on,distance=..8] run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Rocket"},minecraft:item_model="wl:ammo_rocket",minecraft:lore=[{"text": "Rocket Launcher", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "ammo_rocket"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable] 2
scoreboard players set #xp wl.v 10
function wl:skill/gain_mechanics
