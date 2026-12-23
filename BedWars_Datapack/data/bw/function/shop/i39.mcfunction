scoreboard players set #cost bw.v 1
execute if score #big bw.v matches 1 run scoreboard players set #cost bw.v 2
function bw:shop/pay_emerald
execute unless score #ok bw.v matches 1 run return 0
give @s egg[item_name="Bridge Egg"]
