execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.tr3 matches 1.. run return run tellraw @s {text:"Your trap queue is full (3).",color:"red"}
scoreboard players set #cost bw.v 1
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.tr1 matches 1.. run scoreboard players set #cost bw.v 2
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.tr2 matches 1.. run scoreboard players set #cost bw.v 4
function bw:shop/pay_diamond
execute unless score #ok bw.v matches 1 run return 0
function bw:shop/bought {n:"Counter-Offensive"}
execute unless score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.tr1 matches 1.. run return run scoreboard players set @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.tr1 2
execute unless score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.tr2 matches 1.. run return run scoreboard players set @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.tr2 2
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.tr3 2
