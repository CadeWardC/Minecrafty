function wl:gun/read
data modify storage wl:ui d.gun set from storage wl:gun s.name
execute if data storage wl:gun h{scope:"red_dot"} run function wl:bench/fit_add {n:"Red Dot Sight"}
execute if data storage wl:gun h{scope:"scope"} run function wl:bench/fit_add {n:"Rifle Scope"}
execute if data storage wl:gun h{scope:"sniper"} run function wl:bench/fit_add {n:"Sniper Scope"}
execute if data storage wl:gun h{mz:"silencer"} run function wl:bench/fit_add {n:"Silencer"}
execute if data storage wl:gun h{mz:"choke"} run function wl:bench/fit_add {n:"Choke"}
execute if data storage wl:gun h{mz:"long_barrel"} run function wl:bench/fit_add {n:"Long Barrel"}
execute if data storage wl:gun h{mz:"bayonet"} run function wl:bench/fit_add {n:"Bayonet"}
execute if data storage wl:gun h{mg:"ext_mag"} run function wl:bench/fit_add {n:"Extended Mag"}
execute if data storage wl:gun h{mg:"quick_mag"} run function wl:bench/fit_add {n:"Quick Mag"}
execute if data storage wl:gun h{mg:"shell_holder"} run function wl:bench/fit_add {n:"Shell Holder"}
execute if data storage wl:gun h{rail:"flashlight"} run function wl:bench/fit_add {n:"Flashlight"}
execute if data storage wl:gun h{rail:"laser"} run function wl:bench/fit_add {n:"Laser"}
execute if data storage wl:gun h{rail:"launcher"} run function wl:bench/fit_add {n:"Grenade Launcher"}
execute if data storage wl:gun h{rail:"foregrip"} run function wl:bench/fit_add {n:"Foregrip"}
execute if data storage wl:gun h{rail:"bipod"} run function wl:bench/fit_add {n:"Bipod"}
execute if data storage wl:gun h{tr:"rapid_trigger"} run function wl:bench/fit_add {n:"Rapid Trigger"}
execute if data storage wl:gun h{ch:"lucky_charm"} run function wl:bench/fit_add {n:"Lucky Charm"}
