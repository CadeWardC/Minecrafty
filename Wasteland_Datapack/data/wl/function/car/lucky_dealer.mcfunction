execute store result score #r wl.v run random value 1..100
execute if score #r wl.v matches 36.. run return run function wl:car/put_muscle
data merge entity @s {data:{hp:33,fuel:0,broken:1b}}
function wl:car/put_ecar
