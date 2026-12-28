execute unless score #pin wl.v = @s wl.mode run title @a[tag=wl.who] actionbar {"text": "Wrong code. Something heard that", "color": "red"}
execute unless score #pin wl.v = @s wl.mode run playsound minecraft:block.note_block.bass block @a ~ ~ ~ 2 .5
execute unless score #pin wl.v = @s wl.mode run return run function wl:power/noise
execute if score #bk wl.v matches 2 if score @s wl.mode = #bk_code wl.v run scoreboard players set #bk wl.v 3
function wl:power/on
function wl:bunker/open_door
title @a[tag=wl.who] actionbar {"text": "The bunker is open", "color": "gold"}
scoreboard players set #xp wl.v 60
execute as @a[tag=wl.who,limit=1] at @s run function wl:skill/gain_scavenging
