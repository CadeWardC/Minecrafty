scoreboard players set #swap wl.v 0
execute if score #own wl.v matches 1 run return run data modify storage wl:gun h.want set value "none"
execute if score #own wl.v matches 3..4 run return run data modify storage wl:gun h.want set value "none"
data modify storage wl:gun h.want set value ""
execute if data storage wl:gun h{want:""} if items entity @s hotbar.* *[minecraft:custom_data~{wl:"ammo_fire"}] run data modify storage wl:gun h.want set value "fire"
execute if data storage wl:gun h{want:""} if items entity @s hotbar.* *[minecraft:custom_data~{wl:"ammo_shock"}] run data modify storage wl:gun h.want set value "shock"
execute if data storage wl:gun h{want:""} if items entity @s hotbar.* *[minecraft:custom_data~{wl:"ammo_ap"}] run data modify storage wl:gun h.want set value "ap"
execute if data storage wl:gun h{want:""} if data storage wl:gun h{kind:"none"} run data modify storage wl:gun h.want set value "none"
execute if data storage wl:gun h{want:""} run function wl:gun/any_normal
scoreboard players set #swap wl.v 0
execute store success score #swap wl.v run data modify storage wl:gun h.want set from storage wl:gun h.kind
execute if score #swap wl.v matches 0 run return 0
# that wrote over it, so find it again
data modify storage wl:gun h.want set value "none"
execute if items entity @s hotbar.* *[minecraft:custom_data~{wl:"ammo_fire"}] run return run function wl:gun/want_fire
execute if items entity @s hotbar.* *[minecraft:custom_data~{wl:"ammo_shock"}] run return run function wl:gun/want_shock
execute if items entity @s hotbar.* *[minecraft:custom_data~{wl:"ammo_ap"}] run return run function wl:gun/want_ap
function wl:gun/normal with storage wl:gun h
