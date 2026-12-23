scoreboard players set #cost bw.v 2
execute if score #big bw.v matches 1 run scoreboard players set #cost bw.v 4
function bw:shop/pay_diamond
execute unless score #ok bw.v matches 1 run return 0
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.forge 1
function bw:shop/bought {n:"Forge I"}
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.gen,limit=1] bw.rate 150
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.gen,limit=1] bw.capi 41
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.gen,limit=1] bw.capg 14
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.gen,limit=1] bw.erate 0
