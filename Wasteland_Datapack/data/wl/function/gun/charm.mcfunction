execute store result score #r wl.v run random value 1..100
execute if score #r wl.v matches 31.. run return 0
execute store result storage wl:gun c.n int 1 run random value 1..2
function wl:gun/charm_drop with storage wl:gun c
playsound minecraft:entity.experience_orb.pickup player @a ~ ~ ~ .4 1.4
