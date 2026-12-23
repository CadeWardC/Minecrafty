scoreboard players set #dtier bw.v 2
execute if score #dt bw.v matches 12.. run scoreboard players set #dt bw.v 12
tellraw @a[tag=bw.in] ["",{text:"Diamond Generators",color:"aqua"},{text:" are now Tier ",color:"yellow"},{text:"III",color:"red"}]
