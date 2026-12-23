execute if score @s bw.axe matches 4.. run return run tellraw @s {text:"You already have that!",color:"red"}
execute if score @s bw.axe matches 0 run return run function bw:shop/axe1
execute if score @s bw.axe matches 1 run return run function bw:shop/axe2
execute if score @s bw.axe matches 2 run return run function bw:shop/axe3
execute if score @s bw.axe matches 3 run return run function bw:shop/axe4
