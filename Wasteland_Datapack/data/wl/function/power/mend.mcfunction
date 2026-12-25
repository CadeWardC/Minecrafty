execute if score @s wl.hp matches ..-1 run scoreboard players set @s wl.hp 0
scoreboard players add @s wl.hp 3
execute if score @s wl.hp > #full wl.v run scoreboard players operation @s wl.hp = #full wl.v
particle minecraft:electric_spark ~ ~1 ~ .6 .4 .6 .1 6
scoreboard players operation #odd wl.v = #beat wl.v
execute if score #beat wl.v matches 0..9 run playsound minecraft:block.anvil.use block @a ~ ~ ~ .2 1.6
