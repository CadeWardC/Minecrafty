scoreboard players set @s bw.bed 0
scoreboard players add @a[tag=bw.brk,limit=1] bw.bedsb 1
$tellraw @a[tag=bw.in] ["",{text:"\nBED DESTRUCTION > ",bold:true},{text:"$(n) Bed",color:"$(c)"},{text:" was destroyed by ",color:"gray"},{selector:"@a[tag=bw.brk,limit=1]"},{text:"!\n",color:"gray"}]
execute as @a[tag=bw.in] at @s run playsound entity.ender_dragon.growl master @s ~ ~ ~ 0.6 1.2
execute as @a[tag=bw.in,scores={bw.state=1..2}] if score @s bw.team = #mt bw.v run function bw:bed/lost
