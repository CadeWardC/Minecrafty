scoreboard players set #cost bw.v 6
execute if score #big bw.v matches 1 run scoreboard players set #cost bw.v 12
function bw:shop/pay_diamond
execute unless score #ok bw.v matches 1 run return 0
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.forge 3
function bw:shop/bought {n:"Forge III"}
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.gen,limit=1] bw.rate 200
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.gen,limit=1] bw.capi 64
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.gen,limit=1] bw.capg 29
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.gen,limit=1] bw.erate 1
