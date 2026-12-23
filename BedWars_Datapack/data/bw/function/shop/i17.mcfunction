scoreboard players set #cost bw.v 10
function bw:shop/pay_iron
execute unless score #ok bw.v matches 1 run return 0
give @s stone_sword[unbreakable={},can_break={blocks:"#bw:breakable"},tooltip_display={hidden_components:["minecraft:can_break","minecraft:can_place_on","minecraft:unbreakable","minecraft:dyed_color"]}]
clear @s wooden_sword
function bw:gear/sync
