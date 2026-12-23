scoreboard players set #state bw.v 4
scoreboard players set #end bw.v 12
tag @a remove bw.winner
execute if score #win bw.v matches 1.. as @a[tag=bw.in] if score @s bw.team = #win bw.v if score @s bw.gid = #gid bw.v run tag @s add bw.winner
title @a[tag=bw.in] times 5 100 20
title @a[tag=bw.in] subtitle {text:"Thanks for playing",color:"gray"}
title @a[tag=bw.in,tag=!bw.winner] title {text:"GAME OVER!",color:"red",bold:true}
title @a[tag=bw.winner] title {text:"VICTORY!",color:"gold",bold:true}
tellraw @a[tag=bw.in] {text:"------------- BED WARS -------------",color:"green",bold:true}
execute if entity @a[tag=bw.winner] run tellraw @a[tag=bw.in] ["",{text:"Winner: ",color:"yellow"},{selector:"@a[tag=bw.winner]"}]
execute unless entity @a[tag=bw.winner] run tellraw @a[tag=bw.in] {text:"It's a draw!",color:"yellow"}
execute as @a[tag=bw.in] if score @s bw.gid = #gid bw.v run tellraw @a[tag=bw.in] ["",{selector:"@s"},{text:": kills ",color:"gray"},{score:{name:"@s",objective:"bw.kills"},color:"white"},{text:", final kills ",color:"gray"},{score:{name:"@s",objective:"bw.finals"},color:"white"},{text:", beds ",color:"gray"},{score:{name:"@s",objective:"bw.bedsb"},color:"white"}]
effect give @a[tag=bw.in,scores={bw.state=1}] resistance 15 4 true
