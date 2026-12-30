execute if entity @s[x_rotation=40..90] run scoreboard players set #go wl.v 0
execute if entity @s[x_rotation=-90..-40] run scoreboard players set #go wl.v 1
execute if predicate wl:sneaking run scoreboard players set #go wl.v 0
execute if entity @s[tag=!wl.inlift] run scoreboard players set @s wl.ls 0
tag @s add wl.inlift
scoreboard players set #want wl.v 1
execute if score #go wl.v matches 0 run scoreboard players set #want wl.v 2
execute if score #go wl.v matches 1 if score #top wl.v matches 1 if score #y wl.v matches 600.. run scoreboard players set #want wl.v 3
execute if score #go wl.v matches 1 if score #top wl.v matches 1 if score #exit wl.v matches 1 if score #y wl.v matches 50.. run scoreboard players set #want wl.v 3
execute unless score @s wl.ls = #want wl.v run function wl:belt/change
execute if score #want wl.v matches 3 if score #exit wl.v matches 1 run return run tp @s ^ ^ ^0.2
# a gentle pull to the middle, weak enough to walk out on any floor
execute align xz positioned ~.5 ~ ~.5 if entity @s[distance=.12..] facing entity @s feet positioned as @s run tp @s ^ ^ ^-.07
