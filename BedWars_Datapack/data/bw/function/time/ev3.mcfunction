scoreboard players set #etier bw.v 2
execute if score #et bw.v matches 30.. run scoreboard players set #et bw.v 30
tellraw @a[tag=bw.in] ["",{text:"Emerald Generators",color:"green"},{text:" are now Tier ",color:"yellow"},{text:"III",color:"red"}]
