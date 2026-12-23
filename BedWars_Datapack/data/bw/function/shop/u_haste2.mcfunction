scoreboard players set #cost bw.v 4
execute if score #big bw.v matches 1 run scoreboard players set #cost bw.v 6
function bw:shop/pay_diamond
execute unless score #ok bw.v matches 1 run return 0
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.haste 2
function bw:shop/bought {n:"Maniac Miner II"}
