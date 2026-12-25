execute if entity @s[tag=wl.d_motion] if entity @e[type=#wl:hostile,tag=!wl.pet,tag=!wl.tread,distance=..12] run scoreboard players set @s wl.hold 20
execute if entity @s[tag=wl.d_tripwire] positioned ~-.5 ~-.5 ~-.5 if entity @e[type=#wl:hostile,tag=!wl.pet,tag=!wl.tread,dx=0,dy=0,dz=0] at @s run function wl:power/trip
