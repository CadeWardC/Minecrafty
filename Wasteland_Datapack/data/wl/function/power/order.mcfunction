scoreboard players add @s wl.mode 1
execute if score @s wl.mode matches 3.. run scoreboard players set @s wl.mode 0
playsound minecraft:block.lever.click block @a ~ ~ ~ .6 1
