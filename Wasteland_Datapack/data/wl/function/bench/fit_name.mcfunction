function wl:gun/read
data modify storage wl:ui d.gun set from storage wl:gun s.name
execute if data storage wl:gun h{scope:"red_dot"} run data modify storage wl:ui d.fit set value "  with Red Dot Sight"
execute if data storage wl:gun h{scope:"scope"} run data modify storage wl:ui d.fit set value "  with Rifle Scope"
execute if data storage wl:gun h{scope:"sniper"} run data modify storage wl:ui d.fit set value "  with Sniper Scope"
