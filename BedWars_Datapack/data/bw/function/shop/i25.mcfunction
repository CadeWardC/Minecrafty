execute if score @s bw.armor matches 1.. run return run tellraw @s {text:"You already have that!",color:"red"}
scoreboard players set #cost bw.v 30
execute if score #big bw.v matches 1 run scoreboard players set #cost bw.v 40
function bw:shop/pay_iron
execute unless score #ok bw.v matches 1 run return 0
scoreboard players set @s bw.armor 1
function bw:gear/armor
