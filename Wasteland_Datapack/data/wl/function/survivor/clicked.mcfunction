data remove entity @s attack
execute if entity @s[tag=!wl.gave] run tag @s add wl.gives
execute store result score #r wl.v run random value 0..39
scoreboard players set #q wl.v 4
execute unless entity @s[tag=wl.gives] run scoreboard players set #q wl.v 10
scoreboard players operation #r wl.v %= #q wl.v
execute if entity @s[tag=wl.gives] if score #r wl.v matches 0 on target run tellraw @s [{"text": "<Survivor> ", "color": "yellow"},{"text": "You're alive! Here, take this. I have enough.", "color": "white"}]
execute if entity @s[tag=wl.gives] if score #r wl.v matches 1 on target run tellraw @s [{"text": "<Survivor> ", "color": "yellow"},{"text": "Don't shoot! I'm not one of them. Take this and be careful.", "color": "white"}]
execute if entity @s[tag=wl.gives] if score #r wl.v matches 2 on target run tellraw @s [{"text": "<Survivor> ", "color": "yellow"},{"text": "I haven't seen anybody in weeks. This is for you.", "color": "white"}]
execute if entity @s[tag=wl.gives] if score #r wl.v matches 3 on target run tellraw @s [{"text": "<Survivor> ", "color": "yellow"},{"text": "You look like you need this more than I do.", "color": "white"}]
execute unless entity @s[tag=wl.gives] if score #r wl.v matches 0 on target run tellraw @s [{"text": "<Survivor> ", "color": "yellow"},{"text": "Stay quiet. They hear everything.", "color": "white"}]
execute unless entity @s[tag=wl.gives] if score #r wl.v matches 1 on target run tellraw @s [{"text": "<Survivor> ", "color": "yellow"},{"text": "I'm staying here. The roof is good and the stairs are narrow.", "color": "white"}]
execute unless entity @s[tag=wl.gives] if score #r wl.v matches 2 on target run tellraw @s [{"text": "<Survivor> ", "color": "yellow"},{"text": "At night they run. Don't be outside then.", "color": "white"}]
execute unless entity @s[tag=wl.gives] if score #r wl.v matches 3 on target run tellraw @s [{"text": "<Survivor> ", "color": "yellow"},{"text": "There are traders in the safe zone. They want scrap.", "color": "white"}]
execute unless entity @s[tag=wl.gives] if score #r wl.v matches 4 on target run tellraw @s [{"text": "<Survivor> ", "color": "yellow"},{"text": "If you see smoke, something crashed. You won't be alone there.", "color": "white"}]
execute unless entity @s[tag=wl.gives] if score #r wl.v matches 5 on target run tellraw @s [{"text": "<Survivor> ", "color": "yellow"},{"text": "The ones with shields only care about bullets from the front.", "color": "white"}]
execute unless entity @s[tag=wl.gives] if score #r wl.v matches 6 on target run tellraw @s [{"text": "<Survivor> ", "color": "yellow"},{"text": "Never stand close to the fat ones when they hiss.", "color": "white"}]
execute unless entity @s[tag=wl.gives] if score #r wl.v matches 7 on target run tellraw @s [{"text": "<Survivor> ", "color": "yellow"},{"text": "Barbed wire holds. Nothing they do breaks it.", "color": "white"}]
execute unless entity @s[tag=wl.gives] if score #r wl.v matches 8 on target run tellraw @s [{"text": "<Survivor> ", "color": "yellow"},{"text": "I had a car once. No fuel, no car.", "color": "white"}]
execute unless entity @s[tag=wl.gives] if score #r wl.v matches 9 on target run tellraw @s [{"text": "<Survivor> ", "color": "yellow"},{"text": "Somebody screams in the subway every night.", "color": "white"}]
playsound minecraft:entity.villager.ambient neutral @a ~ ~ ~ .7 .85
execute if entity @s[tag=wl.gives] on target at @s run loot spawn ~ ~.5 ~ loot wl:cache/survivor
tag @s[tag=wl.gives] add wl.gave
tag @s remove wl.gives
data remove entity @s interaction
