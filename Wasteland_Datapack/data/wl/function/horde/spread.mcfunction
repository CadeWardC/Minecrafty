execute store success score #ok wl.v run spreadplayers ~ ~ 1 7 false @e[type=minecraft:zombie,tag=wl.fresh]
execute if score #ok wl.v matches 0 run tp @e[type=minecraft:zombie,tag=wl.fresh] ~ -600 ~
execute if score #ok wl.v matches 0 run kill @e[type=minecraft:zombie,tag=wl.fresh]
