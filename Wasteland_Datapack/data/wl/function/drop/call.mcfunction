execute if score #drop wl.v matches 1..3 run return run function wl:drop/far_off
execute store result score #r wl.v run random value 1..100
execute if score #r wl.v matches 1..40 run scoreboard players set #dkind wl.v 0
execute if score #r wl.v matches 41..68 run scoreboard players set #dkind wl.v 1
execute if score #r wl.v matches 69..88 run scoreboard players set #dkind wl.v 2
execute if score #r wl.v matches 89..100 run scoreboard players set #dkind wl.v 3
function wl:drop/far_off
