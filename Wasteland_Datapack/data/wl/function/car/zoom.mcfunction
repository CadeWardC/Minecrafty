attribute @a[tag=wl.who,limit=1] minecraft:camera_distance modifier remove wl:ride
execute if entity @e[type=minecraft:pig,tag=wl.me,tag=wl.t_van,distance=..8] run attribute @a[tag=wl.who,limit=1] minecraft:camera_distance modifier add wl:ride 2 add_value
execute if entity @e[type=minecraft:pig,tag=wl.me,tag=wl.t_armored,distance=..8] run attribute @a[tag=wl.who,limit=1] minecraft:camera_distance modifier add wl:ride 2 add_value
execute if entity @e[type=minecraft:pig,tag=wl.me,tag=wl.t_heli,distance=..8] run attribute @a[tag=wl.who,limit=1] minecraft:camera_distance modifier add wl:ride 4 add_value
execute if entity @e[type=minecraft:pig,tag=wl.me,tag=wl.t_chopper,distance=..8] run attribute @a[tag=wl.who,limit=1] minecraft:camera_distance modifier add wl:ride 7 add_value
execute if entity @e[type=minecraft:pig,tag=wl.me,tag=wl.t_plane,distance=..8] run attribute @a[tag=wl.who,limit=1] minecraft:camera_distance modifier add wl:ride 4 add_value
execute if entity @e[type=minecraft:pig,tag=wl.me,tag=wl.t_cargo,distance=..8] run attribute @a[tag=wl.who,limit=1] minecraft:camera_distance modifier add wl:ride 10 add_value
