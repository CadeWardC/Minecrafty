execute store result score #r wl.v run random value 1..100
execute if score #r wl.v matches 16.. run return run function wl:car/put_buggy
data merge entity @s {data:{hp:12,fuel:0,broken:1b}}
function wl:car/put_ebike
