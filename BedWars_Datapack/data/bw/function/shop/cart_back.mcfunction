tag @a remove bw.view
scoreboard players operation #own bw.v = @s bw.id
execute as @a[tag=bw.in] if score @s bw.id = #own bw.v run tag @s add bw.view
tag @e[type=chest_minecart,tag=bw.cur] remove bw.cur
tag @s add bw.cur
execute if items entity @s container.0 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:0}
execute if items entity @s container.1 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:1}
execute if items entity @s container.2 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:2}
execute if items entity @s container.3 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:3}
execute if items entity @s container.4 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:4}
execute if items entity @s container.5 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:5}
execute if items entity @s container.6 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:6}
execute if items entity @s container.7 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:7}
execute if items entity @s container.8 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:8}
execute if items entity @s container.9 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:9}
execute if items entity @s container.10 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:10}
execute if items entity @s container.11 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:11}
execute if items entity @s container.12 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:12}
execute if items entity @s container.13 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:13}
execute if items entity @s container.14 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:14}
execute if items entity @s container.15 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:15}
execute if items entity @s container.16 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:16}
execute if items entity @s container.17 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:17}
execute if items entity @s container.18 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:18}
execute if items entity @s container.19 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:19}
execute if items entity @s container.20 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:20}
execute if items entity @s container.21 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:21}
execute if items entity @s container.22 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:22}
execute if items entity @s container.23 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:23}
execute if items entity @s container.24 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:24}
execute if items entity @s container.25 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:25}
execute if items entity @s container.26 *[!custom_data~{bws:1b}] run function bw:shop/cart_give {s:26}
