scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 0 run function wl:bench/pay_49
give @s minecraft:music_disc_5[minecraft:item_name={"text": "Magnum Ammo"},minecraft:item_model="wl:ammo_magnum",minecraft:lore=[{"text": "Magnum", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "ammo_magnum"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 12

data modify storage wl:ui d.msg set value "Made Magnum Ammo x12"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made Magnum Ammo x12 and kept the materials"
execute if entity @e[type=item_display,tag=wl.d_power_bench,tag=wl.on,distance=..8] run function wl:bench/more_49
scoreboard players set #xp wl.v 5
function wl:skill/gain_mechanics
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
function wl:bench/tab_6
