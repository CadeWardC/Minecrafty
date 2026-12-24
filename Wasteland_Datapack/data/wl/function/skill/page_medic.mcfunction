function wl:skill/need_medic
execute store result storage wl:skill d.medic int 1 run scoreboard players get @s wl.medic
execute store result storage wl:skill d.medic_xp int 1 run scoreboard players get @s wl.medic_xp
execute store result storage wl:skill d.medic_need int 1 run scoreboard players get #need wl.v
scoreboard players set #m wl.v 10
scoreboard players operation #m wl.v *= @s wl.medic
execute store result storage wl:skill d.heal int .1 run scoreboard players get #m wl.v
scoreboard players set #m wl.v 10
scoreboard players operation #m wl.v *= @s wl.medic
execute store result storage wl:skill d.share int .1 run scoreboard players get #m wl.v
scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.medic
execute store result storage wl:skill d.spare int .1 run scoreboard players get #m wl.v
function wl:skill/note_medic with storage wl:skill d
execute if score @s wl.medic matches 50.. run data modify storage wl:skill d.medic_note set value "highest level"
