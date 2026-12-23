scoreboard players set #cost bw.v 4
function bw:shop/pay_emerald
execute unless score #ok bw.v matches 1 run return 0
give @s ender_pearl
