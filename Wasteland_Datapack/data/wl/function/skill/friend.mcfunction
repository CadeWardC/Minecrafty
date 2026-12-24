function wl:skill/missing
execute if score #miss wl.v matches ..0 run return 0
execute if entity @s[nbt={Health:0f}] run return 0
scoreboard players operation #miss wl.v < #share wl.v
scoreboard players operation #done wl.v += #miss wl.v
execute store result storage wl:skill a.s int .125 run scoreboard players add #share wl.v 7
scoreboard players remove #share wl.v 7
function wl:skill/regen with storage wl:skill a
tellraw @s [{"selector":"@a[tag=wl.me,limit=1]","color":"dark_green"},{"text": " patched you up.", "color": "gray"}]
