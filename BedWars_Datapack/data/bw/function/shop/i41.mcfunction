scoreboard players set #cost bw.v 3
execute if score #big bw.v matches 1 run scoreboard players set #cost bw.v 6
function bw:shop/pay_gold
execute unless score #ok bw.v matches 1 run return 0
give @s sponge[can_break={blocks:"#bw:breakable"},can_place_on={blocks:"#bw:solid"},tooltip_display={hidden_components:["minecraft:can_break","minecraft:can_place_on","minecraft:unbreakable","minecraft:dyed_color"]}] 4
