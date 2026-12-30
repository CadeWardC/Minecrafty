kill @s
execute if entity @s[tag=wl.b_workbench] run return run function wl:bench/place_workbench
execute if entity @s[tag=wl.b_attach_bench] run return run function wl:bench/place_attach_bench
execute if entity @s[tag=wl.b_garage_bench] run return run function wl:bench/place_garage_bench
execute if entity @s[tag=wl.b_air_bench] run return run function wl:bench/place_air_bench
execute if entity @s[tag=wl.b_elec_bench] run return run function wl:bench/place_elec_bench
# the Gunsmithing Bench goes on a wall now
execute positioned ~ ~.5 ~ run function wl:gw/place
