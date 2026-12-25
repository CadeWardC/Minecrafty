execute store result score #r wl.v run random value 1..100
execute if score #night wl.v matches 0 if score #r wl.v matches 7.. run return 0
execute if score #r wl.v matches 36.. run return 0
function wl:beast/room
execute if score #n wl.v matches 6.. run return 0
execute store result score #r wl.v run random value 1..10
execute if score #r wl.v matches ..6 run return run function wl:beast/dogs
function wl:beast/birds
