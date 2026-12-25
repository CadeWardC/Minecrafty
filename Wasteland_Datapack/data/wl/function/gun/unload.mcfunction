function wl:gun/unload_n with storage wl:gun h
scoreboard players set #ammo wl.v 0
data modify storage wl:gun h.kind set from storage wl:gun h.want
data modify storage wl:gun s.tag set value ""
execute if data storage wl:gun h{kind:"fire"} run data modify storage wl:gun s.tag set value "  Fire"
execute if data storage wl:gun h{kind:"shock"} run data modify storage wl:gun s.tag set value "  Shock"
execute if data storage wl:gun h{kind:"ap"} run data modify storage wl:gun s.tag set value "  Piercing"
