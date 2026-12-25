scoreboard players add #nk wl.v 1
execute if score #nk wl.v matches 20.. run scoreboard players set #nk wl.v 0
execute if score #nk wl.v matches 11 run function wl:nuke/second
execute as @a[scores={wl.pin=1..}] at @s run function wl:bunker/typed
