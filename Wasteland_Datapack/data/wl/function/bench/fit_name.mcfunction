function wl:gun/read
data modify storage wl:ui d.gun set from storage wl:gun s.name
execute if data storage wl:gun h{scope:"red_dot"} run function wl:bench/fit_add {n:"Red Dot Sight"}
execute if data storage wl:gun h{scope:"scope"} run function wl:bench/fit_add {n:"Rifle Scope"}
execute if data storage wl:gun h{scope:"sniper"} run function wl:bench/fit_add {n:"Sniper Scope"}
execute if data storage wl:gun h{sil:1} run function wl:bench/fit_add {n:"Silencer"}
execute if data storage wl:gun h{big:1} run function wl:bench/fit_add {n:"Extended Mag"}
execute if data storage wl:gun h{rail:"flashlight"} run function wl:bench/fit_add {n:"Flashlight"}
execute if data storage wl:gun h{rail:"laser"} run function wl:bench/fit_add {n:"Laser"}
execute if data storage wl:gun h{rail:"launcher"} run function wl:bench/fit_add {n:"Grenade Launcher"}
