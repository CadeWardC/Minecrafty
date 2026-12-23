tag @a remove bw.mate
execute as @a[tag=bw.in,scores={bw.state=1..2}] if score @s bw.team = #mt bw.v run tag @s add bw.mate
$tellraw @a[tag=bw.in,tag=bw.mate] ["",{selector:"@s"},{text:" purchased ",color:"green"},{text:"$(n)",color:"gold"}]
