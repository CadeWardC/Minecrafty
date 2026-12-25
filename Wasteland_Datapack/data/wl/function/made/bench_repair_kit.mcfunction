advancement revoke @s only wl:made/bench_repair_kit
execute unless entity @e[type=interaction,tag=wl.b_workbench,distance=..9] run return run function wl:made/bench_repair_kit_no
scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.building
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 1 run give @s minecraft:music_disc_5[minecraft:consumable={"consume_seconds": 1, "animation": "none", "sound": "minecraft:block.anvil.hit", "has_consume_particles": false},minecraft:item_name={"text": "Repair Kit"},minecraft:item_model="wl:repair_kit",minecraft:lore=[{"text": "Repairs barricades, machines and vehicles", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "repair_kit"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable] 1
execute if score #lucky wl.v matches 1 run title @s actionbar {"text": "Twice as much", "color": "green"}

scoreboard players set #xp wl.v 7
function wl:skill/gain_building
