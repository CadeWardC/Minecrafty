execute if score @s bw.pick matches 4.. run return run tellraw @s {text:"You already have that!",color:"red"}
execute if score @s bw.pick matches 0 run return run function bw:shop/pick1
execute if score @s bw.pick matches 1 run return run function bw:shop/pick2
execute if score @s bw.pick matches 2 run return run function bw:shop/pick3
execute if score @s bw.pick matches 3 run return run function bw:shop/pick4
