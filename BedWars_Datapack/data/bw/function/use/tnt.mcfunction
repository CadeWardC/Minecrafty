scoreboard players set @s bw.utnt 0
scoreboard players set #ray bw.v 70
scoreboard players set #lit bw.v 0
execute anchored eyes positioned ^ ^ ^ run function bw:use/tnt_ray
# looked away in that instant: search around the player instead
execute if score #lit bw.v matches 0 run function bw:use/tnt_scan
