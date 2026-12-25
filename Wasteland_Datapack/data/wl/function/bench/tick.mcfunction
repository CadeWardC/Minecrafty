execute unless block ~ ~.5 ~ minecraft:jukebox run return run function wl:bench/broken
scoreboard players set #b wl.v 1
execute if entity @s[tag=wl.b_workbench] run scoreboard players set #b wl.v 0
execute if entity @s[tag=wl.b_attach_bench] run scoreboard players set #b wl.v 2
execute if entity @s[tag=wl.b_garage_bench] run scoreboard players set #b wl.v 3
execute if entity @s[tag=wl.b_air_bench] run scoreboard players set #b wl.v 4
execute if entity @s[tag=wl.b_elec_bench] run scoreboard players set #b wl.v 5
execute if data entity @s interaction on target at @s run function wl:bench/open
data remove entity @s interaction
execute unless data entity @s attack run return 0
scoreboard players set #sneak wl.v 0
execute on attacker if predicate wl:sneaking run scoreboard players set #sneak wl.v 1
execute if score #sneak wl.v matches 0 on attacker run title @s actionbar {"text": "Sneak and punch to pick up the bench", "color": "yellow"}
data remove entity @s attack
execute if score #sneak wl.v matches 1 run setblock ~ ~.5 ~ minecraft:air
execute if score #sneak wl.v matches 1 run function wl:bench/broken
