execute store success score #ok wl.v run spreadplayers ~ ~ 1 5 false @e[tag=wl.new_beast]
execute if score #ok wl.v matches 0 as @e[tag=wl.new_beast] run function wl:beast/gone
tag @e[tag=wl.new_beast] remove wl.new_beast
