execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{}}] run return run function wl:bench/fit_hold
function wl:gun/read
execute if data storage wl:gun h{ch:"lucky_charm"} run return run function wl:bench/fit
execute store result score #n wl.v run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"lucky_charm"}] 0
execute if score #n wl.v matches 0 run return run function wl:bench/fit_lucky_charm_missing
execute store success score #n wl.v run function wl:bench/fit_lucky_charm_ok with storage wl:gun h
execute if score #n wl.v matches 0 run return run function wl:bench/fit_lucky_charm_wrong
clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"lucky_charm"}] 1
data modify storage wl:ui o set from storage wl:gun h
data modify storage wl:gun h.ch set value "lucky_charm"
function wl:gun/make_it with storage wl:gun h
function wl:gun/stop

data modify storage wl:ui d.msg set value "Fitted Lucky Charm"
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1.3
function wl:bench/fit
