execute store result score #n wl.v if entity @a[gamemode=!creative,gamemode=!spectator,tag=!wl.safe,distance=..64]
execute if score #dkind wl.v matches 0 run function wl:drop/chute
execute if score #dkind wl.v matches 1 run function wl:drop/wreck_heli
execute if score #dkind wl.v matches 2 run function wl:drop/wreck_cargo
execute if score #dkind wl.v matches 3 run function wl:drop/wreck_gunship
execute if score #dkind wl.v matches 0 run function wl:drop/guard_crate
execute if score #dkind wl.v matches 1 run function wl:drop/guard_heli
execute if score #dkind wl.v matches 2 run function wl:drop/guard_cargo
execute if score #dkind wl.v matches 3 run function wl:drop/guard_gunship
