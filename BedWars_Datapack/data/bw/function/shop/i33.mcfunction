scoreboard players set #cost bw.v 30
function bw:shop/pay_iron
execute unless score #ok bw.v matches 1 run return 0
give @s snowball[item_name="Bed Bug"]
