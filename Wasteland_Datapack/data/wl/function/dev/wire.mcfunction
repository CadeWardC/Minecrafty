execute positioned ~-.5 ~-.5 ~-.5 unless entity @e[type=#wl:hostile,tag=!wl.pet,dx=0,dy=0,dz=0] run return 0
scoreboard players set @s wl.pw 4
execute positioned ~-.5 ~-.5 ~-.5 run effect give @e[type=#wl:hostile,tag=!wl.pet,dx=0,dy=0,dz=0] minecraft:slowness 2 3 true
execute positioned ~-.5 ~-.5 ~-.5 as @e[type=#wl:hostile,tag=!wl.pet,dx=0,dy=0,dz=0] run damage @s 1 wl:trap
