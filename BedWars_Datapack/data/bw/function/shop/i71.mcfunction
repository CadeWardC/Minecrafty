execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.prot matches 4.. run return run tellraw @s {text:"You already have that!",color:"red"}
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.prot matches 0 run return run function bw:shop/u_prot1 with storage bw:tmp tm
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.prot matches 1 run return run function bw:shop/u_prot2 with storage bw:tmp tm
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.prot matches 2 run return run function bw:shop/u_prot3 with storage bw:tmp tm
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.prot matches 3 run return run function bw:shop/u_prot4 with storage bw:tmp tm
