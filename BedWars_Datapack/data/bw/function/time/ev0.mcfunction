scoreboard players set #dtier bw.v 1
execute if score #dt bw.v matches 24.. run scoreboard players set #dt bw.v 24
tellraw @a[tag=bw.in] ["",{text:"Diamond Generators",color:"aqua"},{text:" are now Tier ",color:"yellow"},{text:"II",color:"red"}]
