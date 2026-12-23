data modify storage wl:ui d.gun set value "nothing"
data modify storage wl:ui d.fit set value ""
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{}}] run function wl:bench/fit_name
function wl:bench/fit_show with storage wl:ui d
