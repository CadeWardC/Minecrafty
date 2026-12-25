scoreboard players add @s wl.rounds 0
execute store result score #n wl.v run clear @a[tag=wl.who,limit=1] minecraft:music_disc_5[minecraft:custom_data~{wl:"ammo_rifle"}] 0
scoreboard players set #a wl.v 256
scoreboard players operation #a wl.v -= @s wl.rounds
scoreboard players operation #n wl.v < #a wl.v
scoreboard players set #a wl.v 64
scoreboard players operation #n wl.v < #a wl.v
execute if score #n wl.v matches ..0 run return run title @a[tag=wl.who] actionbar {"text": "The gun is full", "color": "yellow"}
execute store result storage wl:car g.n int 1 run scoreboard players get #n wl.v
function wl:car/load_take with storage wl:car g
scoreboard players operation @s wl.rounds += #n wl.v
playsound wl:reload_end block @a ~ ~ ~
function wl:car/tell
