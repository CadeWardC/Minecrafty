playsound minecraft:block.smithing_table.use block @s ~ ~ ~ .6 1.2
execute if score #b wl.v matches 0 run function wl:bench/main_workbench
execute if score #b wl.v matches 1 run function wl:bench/main_gun_bench
execute if score #b wl.v matches 2 run function wl:bench/main_attach_bench
execute if score #b wl.v matches 3 run function wl:bench/main_garage_bench
execute if score #b wl.v matches 4 run function wl:bench/main_air_bench
execute if score #b wl.v matches 5 run function wl:bench/main_elec_bench
