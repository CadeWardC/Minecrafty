execute if score @s bw.shears matches 1 run return run tellraw @s {text:"You already have that!",color:"red"}
scoreboard players set #cost bw.v 20
function bw:shop/pay_iron
execute unless score #ok bw.v matches 1 run return 0
scoreboard players set @s bw.shears 1
function bw:gear/sync
