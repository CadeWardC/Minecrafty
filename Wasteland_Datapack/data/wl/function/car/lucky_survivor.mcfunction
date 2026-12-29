execute store result score #r wl.v run random value 1..100
execute if score #r wl.v matches 13.. run return run function wl:car/put_zombie

function wl:car/put_survivor
