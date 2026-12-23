scoreboard players remove @s bw.life 1
execute if score @s bw.life matches ..0 run return run function bw:shop/cart_end
execute store result score #q bw.v if items entity @s container.* *[custom_data~{bws:1b}]
execute unless score #q bw.v = @s bw.exp run function bw:shop/cart_fill
