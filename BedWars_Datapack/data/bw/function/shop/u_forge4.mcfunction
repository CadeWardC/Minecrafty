scoreboard players set #cost bw.v 8
execute if score #big bw.v matches 1 run scoreboard players set #cost bw.v 16
function bw:shop/pay_diamond
execute unless score #ok bw.v matches 1 run return 0
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.forge 4
function bw:shop/bought {n:"Forge IV"}
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.gen,limit=1] bw.rate 300
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.gen,limit=1] bw.capi 120
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.gen,limit=1] bw.capg 80
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.gen,limit=1] bw.erate 2
