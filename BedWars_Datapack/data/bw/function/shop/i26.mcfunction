execute if score @s bw.armor matches 2.. run return run tellraw @s {text:"You already have that!",color:"red"}
scoreboard players set #cost bw.v 12
function bw:shop/pay_gold
execute unless score #ok bw.v matches 1 run return 0
scoreboard players set @s bw.armor 2
function bw:gear/armor
