execute store result storage bw:tmp l.n int 1 store result score #n bw.v run clear @s iron_ingot 0
execute if score #n bw.v matches 1.. run data merge storage bw:tmp {l:{i:"iron_ingot",w:"Iron",c:"white"}}
execute if score #n bw.v matches 1.. run function bw:player/loot_give with storage bw:tmp l
execute store result storage bw:tmp l.n int 1 store result score #n bw.v run clear @s gold_ingot 0
execute if score #n bw.v matches 1.. run data merge storage bw:tmp {l:{i:"gold_ingot",w:"Gold",c:"gold"}}
execute if score #n bw.v matches 1.. run function bw:player/loot_give with storage bw:tmp l
execute store result storage bw:tmp l.n int 1 store result score #n bw.v run clear @s diamond 0
execute if score #n bw.v matches 1.. run data merge storage bw:tmp {l:{i:"diamond",w:"Diamond",c:"aqua"}}
execute if score #n bw.v matches 1.. run function bw:player/loot_give with storage bw:tmp l
execute store result storage bw:tmp l.n int 1 store result score #n bw.v run clear @s emerald 0
execute if score #n bw.v matches 1.. run data merge storage bw:tmp {l:{i:"emerald",w:"Emerald",c:"green"}}
execute if score #n bw.v matches 1.. run function bw:player/loot_give with storage bw:tmp l
