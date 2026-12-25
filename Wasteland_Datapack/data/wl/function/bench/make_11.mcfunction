scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 0 run function wl:bench/pay_11
give @s minecraft:gunpowder 3

data modify storage wl:ui d.msg set value "Made Gunpowder x3"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made Gunpowder x3 and kept the materials"
execute if entity @e[type=item_display,tag=wl.d_power_bench,tag=wl.on,distance=..8] run function wl:bench/more_11
scoreboard players set #xp wl.v 2
function wl:skill/gain_mechanics
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
function wl:bench/tab_2
