execute unless score #diff wl.v matches 0 run tellraw @a[predicate=wl:overworld] {"text": "Night. They are faster now, and they see farther.", "color": "dark_red"}
execute unless score #diff wl.v matches 0 as @a[predicate=wl:overworld] at @s run playsound wl:scream hostile @s ~ ~ ~ .4 .6
