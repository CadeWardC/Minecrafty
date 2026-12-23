scoreboard players set #cost bw.v 4
execute if score #big bw.v matches 1 run scoreboard players set #cost bw.v 8
function bw:shop/pay_diamond
execute unless score #ok bw.v matches 1 run return 0
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.forge 2
function bw:shop/bought {n:"Forge II"}
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.gen,limit=1] bw.rate 200
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.gen,limit=1] bw.capi 48
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.gen,limit=1] bw.capg 21
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.gen,limit=1] bw.erate 0
