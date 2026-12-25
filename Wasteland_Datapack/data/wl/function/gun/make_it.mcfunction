function wl:gun/numbers
execute store result storage wl:gun h.magn int 1 run scoreboard players get #mag wl.v
data merge storage wl:gun {h:{more:"",line:"",vid:""}}
execute if data storage wl:gun h{mg:"ext_mag"} run function wl:gun/make_name {n:"Extended Mag"}
execute if data storage wl:gun h{mg:"quick_mag"} run function wl:gun/make_name {n:"Quick Mag"}
execute if data storage wl:gun h{mg:"shell_holder"} run function wl:gun/make_name {n:"Shell Holder"}
execute if data storage wl:gun h{tr:"rapid_trigger"} run function wl:gun/make_name {n:"Rapid Trigger"}
execute if data storage wl:gun h{ch:"lucky_charm"} run function wl:gun/make_name {n:"Lucky Charm"}
execute unless data storage wl:gun h{more:""} run function wl:gun/make_line with storage wl:gun h
function wl:gun/make_vid with storage wl:gun h
execute unless data storage wl:gun h{scope:"none"} run function wl:gun/make_vid_scope with storage wl:gun h
execute unless data storage wl:gun h{mz:"none"} run function wl:gun/make_vid_mz with storage wl:gun h
execute unless data storage wl:gun h{rail:"none"} run function wl:gun/make_vid_rail with storage wl:gun h
function wl:gun/make_go with storage wl:gun h
