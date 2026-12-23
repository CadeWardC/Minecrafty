scoreboard players set #cost bw.v 5
function bw:shop/pay_diamond
execute unless score #ok bw.v matches 1 run return 0
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.dragon 1
function bw:shop/bought {n:"Dragon Buff"}
