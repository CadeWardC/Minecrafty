function wl:skill/need_mechanics
execute store result storage wl:skill d.mechanics int 1 run scoreboard players get @s wl.mechanics
execute store result storage wl:skill d.mechanics_xp int 1 run scoreboard players get @s wl.mechanics_xp
execute store result storage wl:skill d.mechanics_need int 1 run scoreboard players get #need wl.v
scoreboard players set #m wl.v 10
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result storage wl:skill d.fix int .1 run scoreboard players get #m wl.v
scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result storage wl:skill d.save int .1 run scoreboard players get #m wl.v
function wl:skill/note_mechanics with storage wl:skill d
execute if score @s wl.mechanics matches 50.. run data modify storage wl:skill d.mechanics_note set value "highest level"
