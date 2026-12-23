scoreboard players set #a wl.v 0
execute as @e[type=#wl:diggers,distance=..2.6] run scoreboard players operation #a wl.v += @s wl.dig
execute if score #a wl.v matches 0 run return 0
scoreboard players operation @s wl.hp -= #a wl.v
playsound minecraft:entity.zombie.attack_iron_door hostile @a ~ ~ ~ .6 1
