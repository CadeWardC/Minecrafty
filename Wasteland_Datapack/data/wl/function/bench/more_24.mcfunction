# a powered bench
give @s minecraft:gunpowder 3
data modify storage wl:ui d.msg set value "Made Gunpowder x6"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made Gunpowder x6 and kept the materials"
