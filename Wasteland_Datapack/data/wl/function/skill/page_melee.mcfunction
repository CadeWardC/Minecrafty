function wl:skill/need_melee
execute store result storage wl:skill d.melee int 1 run scoreboard players get @s wl.melee
execute store result storage wl:skill d.melee_xp int 1 run scoreboard players get @s wl.melee_xp
execute store result storage wl:skill d.melee_need int 1 run scoreboard players get #need wl.v
scoreboard players set #m wl.v 10
scoreboard players operation #m wl.v *= @s wl.melee
execute store result storage wl:skill d.strength int .1 run scoreboard players get #m wl.v
scoreboard players set #m wl.v 20
scoreboard players operation #m wl.v *= @s wl.melee
execute store result storage wl:skill d.shove int .1 run scoreboard players get #m wl.v
function wl:skill/note_melee with storage wl:skill d
execute if score @s wl.melee matches 50.. run data modify storage wl:skill d.melee_note set value "highest level"
