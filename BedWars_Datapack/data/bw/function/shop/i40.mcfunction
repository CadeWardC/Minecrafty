scoreboard players set #cost bw.v 4
function bw:shop/pay_gold
execute unless score #ok bw.v matches 1 run return 0
give @s milk_bucket[item_name="Magic Milk"]
