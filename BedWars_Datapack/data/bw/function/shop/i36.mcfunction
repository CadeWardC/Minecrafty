scoreboard players set #cost bw.v 4
execute if score #big bw.v matches 1 run scoreboard players set #cost bw.v 8
function bw:shop/pay_gold
execute unless score #ok bw.v matches 1 run return 0
give @s tnt[can_place_on={blocks:"#bw:solid"},tooltip_display={hidden_components:["minecraft:can_break","minecraft:can_place_on","minecraft:unbreakable","minecraft:dyed_color"]}] 1
