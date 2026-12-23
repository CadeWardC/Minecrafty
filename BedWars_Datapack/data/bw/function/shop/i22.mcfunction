scoreboard players set #cost bw.v 12
function bw:shop/pay_gold
execute unless score #ok bw.v matches 1 run return 0
give @s bow[unbreakable={}]
