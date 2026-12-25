execute store result score #r wl.v run random value 1..100
execute if score #r wl.v matches 31.. run return 0
data merge entity @s {data:{hp:105,fuel:0,broken:1b}}
function wl:car/put_armored
