function wl:skill/need_building
execute store result storage wl:skill d.building int 1 run scoreboard players get @s wl.building
execute store result storage wl:skill d.building_xp int 1 run scoreboard players get @s wl.building_xp
execute store result storage wl:skill d.building_need int 1 run scoreboard players get #need wl.v
scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.building
execute store result storage wl:skill d.double int .1 run scoreboard players get #m wl.v
scoreboard players set #m wl.v 10
scoreboard players operation #m wl.v *= @s wl.building
execute store result storage wl:skill d.keep_kit int .1 run scoreboard players get #m wl.v
function wl:skill/note_building with storage wl:skill d
execute if score @s wl.building matches 50.. run data modify storage wl:skill d.building_note set value "highest level"
