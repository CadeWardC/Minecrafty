scoreboard players set #cost bw.v 4
function bw:shop/pay_emerald
execute unless score #ok bw.v matches 1 run return 0
give @s obsidian[can_break={blocks:"#bw:breakable"},can_place_on={blocks:"#bw:solid"},tooltip_display={hidden_components:["minecraft:can_break","minecraft:can_place_on","minecraft:unbreakable","minecraft:dyed_color"]}] 4
