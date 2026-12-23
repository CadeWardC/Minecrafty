scoreboard players set #cost bw.v 20
function bw:shop/pay_gold
execute unless score #ok bw.v matches 1 run return 0
give @s bow[enchantments={"minecraft:power":1},unbreakable={}]
