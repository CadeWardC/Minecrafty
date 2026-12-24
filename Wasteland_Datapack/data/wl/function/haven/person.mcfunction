kill @e[type=minecraft:interaction,tag=wl.shop,distance=..1.5]
execute if entity @s[tag=wl.w_guns] run function wl:haven/make_guns
execute if entity @s[tag=wl.w_garage] run function wl:haven/make_garage
execute if entity @s[tag=wl.w_doctor] run function wl:haven/make_doctor
execute if entity @s[tag=wl.w_guard] run function wl:haven/make_guard
