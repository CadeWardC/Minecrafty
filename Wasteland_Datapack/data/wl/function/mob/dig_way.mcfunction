# up: clear headroom and leave a step. Down: dig out the floor when right above. Otherwise straight on, then a little to each side
execute if score #dy wl.v matches 15.. run function wl:mob/dig_up
execute if score #dug wl.v matches 0 if score #dy wl.v matches ..-15 at @s if entity @a[tag=wl.prey,distance=..12] run function wl:mob/dig_down
execute if score #dug wl.v matches 0 run function wl:mob/dig_front
execute if score #dug wl.v matches 0 rotated ~50 ~ run function wl:mob/dig_front
execute if score #dug wl.v matches 0 rotated ~-50 ~ run function wl:mob/dig_front
