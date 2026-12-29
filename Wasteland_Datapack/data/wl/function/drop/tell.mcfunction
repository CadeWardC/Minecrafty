function wl:drop/find
execute if score #far wl.v matches 400.. run return 0
execute if score #dkind wl.v matches 0 run function wl:drop/tell_crate with storage wl:raid d
execute if score #dkind wl.v matches 1 run function wl:drop/tell_heli with storage wl:raid d
execute if score #dkind wl.v matches 2 run function wl:drop/tell_cargo with storage wl:raid d
execute if score #dkind wl.v matches 3 run function wl:drop/tell_gunship with storage wl:raid d
execute if score #dkind wl.v matches 0 run playsound wl:prop master @s ~ ~ ~ .8
execute if score #dkind wl.v matches 1 run playsound wl:boom master @s ~ ~ ~ .6 .6
execute if score #dkind wl.v matches 2 run playsound wl:boom master @s ~ ~ ~ .6 .6
execute if score #dkind wl.v matches 3 run playsound wl:boom master @s ~ ~ ~ .6 .6
