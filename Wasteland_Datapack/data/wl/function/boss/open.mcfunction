execute store result score #n wl.v run clear @s *[minecraft:custom_data~{wl:"soul"}] 0
execute store result storage wl:boss u.n int 1 run scoreboard players get #n wl.v
execute store result storage wl:boss u.r int 1 run scoreboard players get #summoned wl.v
function wl:boss/menu with storage wl:boss u
