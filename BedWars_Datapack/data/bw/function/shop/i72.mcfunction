execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.haste matches 2.. run return run tellraw @s {text:"You already have that!",color:"red"}
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.haste matches 0 run return run function bw:shop/u_haste1 with storage bw:tmp tm
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.haste matches 1 run return run function bw:shop/u_haste2 with storage bw:tmp tm
