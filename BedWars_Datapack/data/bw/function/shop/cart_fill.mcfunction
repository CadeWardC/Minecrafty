function bw:shop/cart_back
scoreboard players operation #pg bw.v = @s bw.page
execute as @a[tag=bw.view,limit=1] run function bw:shop/cdraw
execute store result score @s bw.exp if items entity @s container.* *[custom_data~{bws:1b}]
