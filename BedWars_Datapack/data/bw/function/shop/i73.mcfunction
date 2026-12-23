execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.forge matches 4.. run return run tellraw @s {text:"You already have that!",color:"red"}
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.forge matches 0 run return run function bw:shop/u_forge1 with storage bw:tmp tm
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.forge matches 1 run return run function bw:shop/u_forge2 with storage bw:tmp tm
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.forge matches 2 run return run function bw:shop/u_forge3 with storage bw:tmp tm
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.forge matches 3 run return run function bw:shop/u_forge4 with storage bw:tmp tm
