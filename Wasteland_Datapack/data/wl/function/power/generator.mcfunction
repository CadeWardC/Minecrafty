execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:music_disc_5[minecraft:custom_data~{wl:"fuel_can"}] run return run function wl:power/fill
execute if entity @s[tag=!wl.on] unless score @s wl.tank matches 1.. run return 0
function wl:power/toggle
