execute if items entity @s weapon.mainhand minecraft:warped_fungus_on_a_stick unless score @s wl.rmbt matches 6.. run return 0
execute unless items entity @s weapon.mainhand minecraft:warped_fungus_on_a_stick unless score @s wl.hold matches 1.. run return 0
function wl:gun/read
execute if score #auto wl.v matches 1 if score #own wl.v matches 0 run function wl:gun/mode_next
