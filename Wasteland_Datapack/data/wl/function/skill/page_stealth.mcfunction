function wl:skill/need_stealth
execute store result storage wl:skill d.stealth int 1 run scoreboard players get @s wl.stealth
execute store result storage wl:skill d.stealth_xp int 1 run scoreboard players get @s wl.stealth_xp
execute store result storage wl:skill d.stealth_need int 1 run scoreboard players get #need wl.v
scoreboard players set #m wl.v 10
scoreboard players operation #m wl.v *= @s wl.stealth
execute store result storage wl:skill d.quiet int .1 run scoreboard players get #m wl.v
scoreboard players set #m wl.v 10
scoreboard players operation #m wl.v *= @s wl.stealth
execute store result storage wl:skill d.ambush int .1 run scoreboard players get #m wl.v
function wl:skill/note_stealth with storage wl:skill d
execute if score @s wl.stealth matches 50.. run data modify storage wl:skill d.stealth_note set value "highest level"
