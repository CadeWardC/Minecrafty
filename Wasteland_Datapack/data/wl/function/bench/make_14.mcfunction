scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 0 run function wl:bench/pay_14
give @s minecraft:music_disc_5[minecraft:item_name={"text": "Shotgun Shells"},minecraft:item_model="wl:ammo_shell",minecraft:lore=[{"text": "Pump and auto shotgun", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "ammo_shell"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 8

data modify storage wl:ui d.msg set value "Made Shotgun Shells x8"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made Shotgun Shells x8 and kept the materials"
execute if entity @e[type=item_display,tag=wl.d_power_bench,tag=wl.on,distance=..8] run function wl:bench/more_14
scoreboard players set #xp wl.v 4
function wl:skill/gain_mechanics
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
function wl:bench/tab_2
