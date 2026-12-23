function wl:skill/need_gunplay
execute store result storage wl:skill d.gunplay int 1 run scoreboard players get @s wl.gunplay
execute store result storage wl:skill d.gunplay_xp int 1 run scoreboard players get @s wl.gunplay_xp
execute store result storage wl:skill d.gunplay_need int 1 run scoreboard players get #need wl.v
scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.gunplay
execute store result storage wl:skill d.damage int .1 run scoreboard players get #m wl.v
scoreboard players set #m wl.v 10
scoreboard players operation #m wl.v *= @s wl.gunplay
execute store result storage wl:skill d.steady int .1 run scoreboard players get #m wl.v
scoreboard players set #m wl.v 6
scoreboard players operation #m wl.v *= @s wl.gunplay
execute store result storage wl:skill d.reload int .1 run scoreboard players get #m wl.v
function wl:skill/note_gunplay with storage wl:skill d
execute if score @s wl.gunplay matches 50.. run data modify storage wl:skill d.gunplay_note set value "highest level"
