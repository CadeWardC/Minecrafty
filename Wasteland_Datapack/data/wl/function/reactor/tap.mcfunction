scoreboard players set #fed wl.v 0
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:music_disc_5[minecraft:custom_data~{wl:"uranium_rod"}] run return run function wl:reactor/feed
execute if entity @s[tag=!wl.on] unless score @s wl.tank matches 1.. run return 0
function wl:power/toggle
