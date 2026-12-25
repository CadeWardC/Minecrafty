function wl:gun/count_ammo
execute if score #left_ammo wl.v matches ..0 if score #ammo wl.v matches 1.. run return run data modify storage wl:gun h.want set from storage wl:gun h.kind
data modify storage wl:gun h.was set from storage wl:gun s.ammo
function wl:gun/normal with storage wl:gun h
function wl:gun/count_ammo
data modify storage wl:gun s.ammo set from storage wl:gun h.was
execute if score #left_ammo wl.v matches 1.. run return run data modify storage wl:gun h.want set value "none"
data modify storage wl:gun h.want set from storage wl:gun h.kind
