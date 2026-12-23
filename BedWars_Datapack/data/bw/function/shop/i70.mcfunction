execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.sharp matches 1.. run return run tellraw @s {text:"You already have that!",color:"red"}
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.sharp matches 0 run return run function bw:shop/u_sharp1 with storage bw:tmp tm
