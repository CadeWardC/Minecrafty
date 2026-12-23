scoreboard players set #cost bw.v 3
execute if score #big bw.v matches 1 run scoreboard players set #cost bw.v 4
function bw:shop/pay_emerald
execute unless score #ok bw.v matches 1 run return 0
give @s diamond_sword[unbreakable={},can_break={blocks:"#bw:breakable"},tooltip_display={hidden_components:["minecraft:can_break","minecraft:can_place_on","minecraft:unbreakable","minecraft:dyed_color"]}]
clear @s wooden_sword
function bw:gear/sync
