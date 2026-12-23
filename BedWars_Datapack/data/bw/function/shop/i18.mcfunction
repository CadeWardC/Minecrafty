scoreboard players set #cost bw.v 7
function bw:shop/pay_gold
execute unless score #ok bw.v matches 1 run return 0
give @s iron_sword[unbreakable={},can_break={blocks:"#bw:breakable"},tooltip_display={hidden_components:["minecraft:can_break","minecraft:can_place_on","minecraft:unbreakable","minecraft:dyed_color"]}]
clear @s wooden_sword
function bw:gear/sync
