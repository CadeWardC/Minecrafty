function wl:mob/turn
tag @s add wl.z
scoreboard players set @s wl.dig 1
scoreboard players add @s wl.chase 0
scoreboard players add @s wl.quiet 0
scoreboard players set @s wl.pw 0
execute unless entity @s[tag=wl.horde] run attribute @s minecraft:follow_range base set 28
execute if score #sly wl.v matches 1 unless entity @s[tag=wl.horde] run function wl:mob/notice
execute if entity @s[type=!minecraft:zombie] run return 0
execute if entity @s[tag=wl.nap] run return run function wl:mob/make/sleeper
execute if entity @s[tag=wl.typed] run return 0
execute if data entity @s {NoAI:1b} run return 0
execute if data entity @s {IsBaby:1b} run return 0
execute store result score #r wl.v run random value 1..1000
# more of the special kinds after dark
execute if score #night wl.v matches 1 store result score #r wl.v run random value 251..1000
execute if score #r wl.v matches 586..725 run function wl:mob/make/runner
execute if score #r wl.v matches 726..785 run function wl:mob/make/spitter
execute if score #r wl.v matches 786..835 run function wl:mob/make/bomber
execute if score #r wl.v matches 836..870 run function wl:mob/make/screamer
execute if score #r wl.v matches 871..905 run function wl:mob/make/riot
execute if score #r wl.v matches 906..940 run function wl:mob/make/roper
execute if score #r wl.v matches 941..985 unless entity @s[tag=wl.horde] run function wl:mob/make/sleeper
execute if score #r wl.v matches 986..1000 run function wl:mob/make/tank
