function wl:skill/need_driving
execute store result storage wl:skill d.driving int 1 run scoreboard players get @s wl.driving
execute store result storage wl:skill d.driving_xp int 1 run scoreboard players get @s wl.driving_xp
execute store result storage wl:skill d.driving_need int 1 run scoreboard players get #need wl.v
scoreboard players set #m wl.v 8
scoreboard players operation #m wl.v *= @s wl.driving
execute store result storage wl:skill d.fuel int .1 run scoreboard players get #m wl.v
scoreboard players set #m wl.v 10
scoreboard players operation #m wl.v *= @s wl.driving
execute store result storage wl:skill d.crash int .1 run scoreboard players get #m wl.v
scoreboard players set #m wl.v 2
scoreboard players operation #m wl.v *= @s wl.driving
execute store result storage wl:skill d.speed int .1 run scoreboard players get #m wl.v
function wl:skill/note_driving with storage wl:skill d
execute if score @s wl.driving matches 50.. run data modify storage wl:skill d.driving_note set value "highest level"
