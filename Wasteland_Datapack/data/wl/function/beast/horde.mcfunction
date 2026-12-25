execute store result score #r wl.v run random value 1..100
execute if score #r wl.v matches 41.. run return 0
function wl:beast/room
execute if score #n wl.v matches ..5 run function wl:beast/dogs
