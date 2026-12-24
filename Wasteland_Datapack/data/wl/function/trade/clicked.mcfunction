data remove entity @s attack
execute if entity @s[tag=wl.w_guns] on target at @s run function wl:trade/hello_guns
execute if entity @s[tag=wl.w_garage] on target at @s run function wl:trade/hello_garage
execute if entity @s[tag=wl.w_doctor] on target at @s run function wl:trade/hello_doctor
data remove entity @s interaction
