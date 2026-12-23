scoreboard players set #cost bw.v 10
function bw:shop/pay_iron
execute unless score #ok bw.v matches 1 run return 0
scoreboard players set @s bw.pick 2
function bw:gear/pick
