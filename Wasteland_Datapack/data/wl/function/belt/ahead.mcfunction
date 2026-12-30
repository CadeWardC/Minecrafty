execute if score #d wl.v matches 0 run data modify storage wl:belt m[2] set value 0.2d
execute if score #d wl.v matches 1 run data modify storage wl:belt m[0] set value -0.2d
execute if score #d wl.v matches 2 run data modify storage wl:belt m[2] set value -0.2d
execute if score #d wl.v matches 3 run data modify storage wl:belt m[0] set value 0.2d
