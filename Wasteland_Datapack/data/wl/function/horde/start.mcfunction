# run as a player: a pack gathers 40 blocks away and comes for them
execute store result score #n wl.v run random value 10..18
# alone or with friends: everybody close by brings a few more. And bigger after dark
execute store result score #m wl.v if entity @a[distance=..96,gamemode=!creative,gamemode=!spectator,tag=!wl.safe]
scoreboard players remove #m wl.v 1
scoreboard players set #w wl.v 5
scoreboard players operation #m wl.v *= #w wl.v
execute if score #m wl.v matches 1.. run scoreboard players operation #n wl.v += #m wl.v
execute if score #night wl.v matches 1 run scoreboard players set #w wl.v 140
execute if score #night wl.v matches 1 run scoreboard players operation #n wl.v *= #w wl.v
execute if score #night wl.v matches 1 run scoreboard players operation #n wl.v /= #100 wl.v
playsound wl:horde hostile @a[distance=..80] ~ ~ ~ 1
tellraw @a[distance=..80] {"text": "You hear a horde coming.", "color": "dark_red"}
scoreboard players set #far wl.v 40
function wl:horde/gather
function wl:beast/horde
