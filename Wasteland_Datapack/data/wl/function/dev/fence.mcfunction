execute if entity @s[tag=!wl.on] run return 0
execute store result score #now wl.v run time query gametime
execute as @e[type=#wl:hostile,tag=!wl.pet,tag=!wl.tread,distance=..2.25] at @s run function wl:power/near
