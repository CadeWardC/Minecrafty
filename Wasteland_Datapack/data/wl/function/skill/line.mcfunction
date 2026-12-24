data modify storage wl:skill tail set value ""
execute unless score @s wl.show matches 1.. run return 0
execute if score @s wl.skill matches 1 run function wl:skill/info_gunplay
execute if score @s wl.skill matches 2 run function wl:skill/info_melee
execute if score @s wl.skill matches 3 run function wl:skill/info_stealth
execute if score @s wl.skill matches 4 run function wl:skill/info_medic
execute if score @s wl.skill matches 5 run function wl:skill/info_scavenging
execute if score @s wl.skill matches 6 run function wl:skill/info_digging
execute if score @s wl.skill matches 7 run function wl:skill/info_building
execute if score @s wl.skill matches 8 run function wl:skill/info_driving
execute if score @s wl.skill matches 9 run function wl:skill/info_mechanics
