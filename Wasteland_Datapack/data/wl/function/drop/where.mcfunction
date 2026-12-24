scoreboard players set @s wl.drop 0
execute unless score #drop wl.v matches 1..3 run return run tellraw @s {"text": "There is no air drop right now", "color": "gray"}
function wl:drop/find
function wl:drop/where_way with storage wl:raid d
