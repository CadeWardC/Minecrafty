function wl:skill/need_digging
execute store result storage wl:skill d.digging int 1 run scoreboard players get @s wl.digging
execute store result storage wl:skill d.digging_xp int 1 run scoreboard players get @s wl.digging_xp
execute store result storage wl:skill d.digging_need int 1 run scoreboard players get #need wl.v
scoreboard players set #m wl.v 8
scoreboard players operation #m wl.v *= @s wl.digging
execute store result storage wl:skill d.dig int .1 run scoreboard players get #m wl.v
scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.digging
execute store result storage wl:skill d.ore int .1 run scoreboard players get #m wl.v
scoreboard players set #m wl.v 1
scoreboard players operation #m wl.v *= @s wl.digging
execute store result storage wl:skill d.find int .1 run scoreboard players get #m wl.v
function wl:skill/note_digging with storage wl:skill d
execute if score @s wl.digging matches 50.. run data modify storage wl:skill d.digging_note set value "highest level"
