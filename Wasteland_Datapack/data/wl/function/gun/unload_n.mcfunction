$data modify storage wl:gun o.ammo set from storage wl:guns all.$(id).none.ammo
execute if data storage wl:gun h{kind:"fire"} run data modify storage wl:gun o.ammo set value "ammo_fire"
execute if data storage wl:gun h{kind:"shock"} run data modify storage wl:gun o.ammo set value "ammo_shock"
execute if data storage wl:gun h{kind:"ap"} run data modify storage wl:gun o.ammo set value "ammo_ap"
execute if score #ammo wl.v matches ..0 run return 0
execute store result storage wl:gun o.n int 1 run scoreboard players get #ammo wl.v
function wl:gun/give_back with storage wl:gun o
