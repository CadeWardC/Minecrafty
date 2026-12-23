function wl:skill/need_scavenging
execute store result storage wl:skill d.scavenging int 1 run scoreboard players get @s wl.scavenging
execute store result storage wl:skill d.scavenging_xp int 1 run scoreboard players get @s wl.scavenging_xp
execute store result storage wl:skill d.scavenging_need int 1 run scoreboard players get #need wl.v
scoreboard players set #m wl.v 10
scoreboard players operation #m wl.v *= @s wl.scavenging
execute store result storage wl:skill d.scrap int .1 run scoreboard players get #m wl.v
scoreboard players set #m wl.v 3
scoreboard players operation #m wl.v *= @s wl.scavenging
execute store result storage wl:skill d.ammo int .1 run scoreboard players get #m wl.v
scoreboard players set #m wl.v 10
scoreboard players operation #m wl.v *= @s wl.scavenging
execute store result storage wl:skill d.salvage int .1 run scoreboard players get #m wl.v
function wl:skill/note_scavenging with storage wl:skill d
execute if score @s wl.scavenging matches 50.. run data modify storage wl:skill d.scavenging_note set value "highest level"
