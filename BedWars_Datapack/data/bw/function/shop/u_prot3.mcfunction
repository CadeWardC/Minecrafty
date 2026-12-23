scoreboard players set #cost bw.v 8
execute if score #big bw.v matches 1 run scoreboard players set #cost bw.v 20
function bw:shop/pay_diamond
execute unless score #ok bw.v matches 1 run return 0
scoreboard players set @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.prot 3
function bw:shop/bought {n:"Reinforced Armor III"}
execute as @a[tag=bw.mate,scores={bw.state=1}] run function bw:gear/armor
