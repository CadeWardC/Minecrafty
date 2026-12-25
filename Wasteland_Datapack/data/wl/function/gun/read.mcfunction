data modify storage wl:gun h set from entity @s SelectedItem.components."minecraft:custom_data".gun
# guns from before 0.7 know nothing about accessories, and those from before 0.8 only a silencer and a bigger magazine
execute unless data storage wl:gun h.rail run data merge storage wl:gun {h:{rail:"none",kind:"none"}}
execute unless data storage wl:gun h.mz run function wl:gun/older
function wl:gun/numbers
