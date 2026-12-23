scoreboard players set #etier bw.v 1
execute if score #et bw.v matches 50.. run scoreboard players set #et bw.v 50
tellraw @a[tag=bw.in] ["",{text:"Emerald Generators",color:"green"},{text:" are now Tier ",color:"yellow"},{text:"II",color:"red"}]
