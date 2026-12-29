scoreboard players set @s wl.drop 0
execute unless score #drop wl.v matches 1..3 run return run tellraw @s {"text": "There is no air drop right now", "color": "gray"}
function wl:drop/find
execute if score #dkind wl.v matches 0 run function wl:drop/where_crate with storage wl:raid d
execute if score #dkind wl.v matches 1 run function wl:drop/where_heli with storage wl:raid d
execute if score #dkind wl.v matches 2 run function wl:drop/where_cargo with storage wl:raid d
execute if score #dkind wl.v matches 3 run function wl:drop/where_gunship with storage wl:raid d
