scoreboard players set #cost bw.v 6
function bw:shop/pay_emerald
execute unless score #ok bw.v matches 1 run return 0
give @s bow[enchantments={"minecraft:power":1,"minecraft:punch":1},unbreakable={}]
