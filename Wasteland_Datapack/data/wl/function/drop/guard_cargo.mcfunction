execute positioned ~4.0 ~ ~0.0 positioned over motion_blocking_no_leaves run function wl:spawn/walker
execute positioned ~-4.2 ~ ~3.9 positioned over motion_blocking_no_leaves run function wl:spawn/walker
execute positioned ~0.6 ~ ~-7.4 positioned over motion_blocking_no_leaves run function wl:spawn/walker
execute positioned ~3.1 ~ ~4.0 positioned over motion_blocking_no_leaves run function wl:spawn/walker
execute positioned ~-6.7 ~ ~-1.2 positioned over motion_blocking_no_leaves run function wl:spawn/walker
execute positioned ~3.8 ~ ~-2.4 positioned over motion_blocking_no_leaves run function wl:spawn/runner
execute positioned ~-1.6 ~ ~6.0 positioned over motion_blocking_no_leaves run function wl:spawn/runner
execute positioned ~-3.6 ~ ~-7.0 positioned over motion_blocking_no_leaves run function wl:spawn/runner
execute positioned ~5.3 ~ ~1.9 positioned over motion_blocking_no_leaves run function wl:spawn/runner
execute positioned ~-6.7 ~ ~2.8 positioned over motion_blocking_no_leaves run function wl:spawn/riot
execute positioned ~2.1 ~ ~-4.5 positioned over motion_blocking_no_leaves run function wl:spawn/riot
execute positioned ~2.0 ~ ~6.4 positioned over motion_blocking_no_leaves run function wl:spawn/spitter
execute positioned ~-3.8 ~ ~-2.2 positioned over motion_blocking_no_leaves run function wl:spawn/spitter
execute positioned ~6.0 ~ ~-1.3 positioned over motion_blocking_no_leaves run function wl:spawn/tank
execute if score #n wl.v matches 2.. positioned ~-4.5 ~ ~6.4 positioned over motion_blocking_no_leaves run function wl:spawn/runner
execute if score #n wl.v matches 2.. positioned ~-0.7 ~ ~-5.5 positioned over motion_blocking_no_leaves run function wl:spawn/runner
execute if score #n wl.v matches 2.. positioned ~5.5 ~ ~4.6 positioned over motion_blocking_no_leaves run function wl:spawn/runner
execute if score #n wl.v matches 3.. positioned ~-4.9 ~ ~0.2 positioned over motion_blocking_no_leaves run function wl:spawn/runner
execute if score #n wl.v matches 3.. positioned ~4.7 ~ ~-4.7 positioned over motion_blocking_no_leaves run function wl:spawn/runner
execute if score #n wl.v matches 3.. positioned ~-0.2 ~ ~4.3 positioned over motion_blocking_no_leaves run function wl:spawn/runner
execute if score #n wl.v matches 4.. positioned ~-3.8 ~ ~-4.6 positioned over motion_blocking_no_leaves run function wl:spawn/runner
execute if score #n wl.v matches 4.. positioned ~7.6 ~ ~1.0 positioned over motion_blocking_no_leaves run function wl:spawn/runner
execute as @e[type=minecraft:zombie,tag=wl.typed,tag=!wl.dguard,distance=..14] run function wl:drop/stays
