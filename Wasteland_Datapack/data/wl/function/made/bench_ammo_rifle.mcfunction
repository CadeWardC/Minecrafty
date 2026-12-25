advancement revoke @s only wl:made/bench_ammo_rifle
execute unless entity @e[type=interaction,tag=wl.b_workbench,distance=..9] run return run function wl:made/bench_ammo_rifle_no
scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 1 run function wl:made/bench_ammo_rifle_back
execute if score #lucky wl.v matches 1 run title @s actionbar {"text": "You kept the materials", "color": "green"}
execute if entity @e[type=item_display,tag=wl.d_power_bench,tag=wl.on,distance=..8] run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Rifle Ammo"},minecraft:item_model="wl:ammo_rifle",minecraft:lore=[{"text": "Assault rifle, hunting rifle, LMG and minigun", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "ammo_rifle"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 20
scoreboard players set #xp wl.v 7
function wl:skill/gain_mechanics
