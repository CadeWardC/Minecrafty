execute if score @s bw.armor matches 3.. run return run tellraw @s {text:"You already have that!",color:"red"}
scoreboard players set #cost bw.v 6
function bw:shop/pay_emerald
execute unless score #ok bw.v matches 1 run return 0
scoreboard players set @s bw.armor 3
function bw:gear/armor
