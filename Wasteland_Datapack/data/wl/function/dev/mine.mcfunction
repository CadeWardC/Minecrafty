execute positioned ~-.5 ~-.5 ~-.5 unless entity @e[type=#wl:hostile,tag=!wl.pet,dx=0,dy=0,dz=0] run return 0
particle minecraft:explosion_emitter ~ ~.5 ~
playsound minecraft:entity.generic.explode block @a ~ ~ ~ 3 1.1
execute as @e[type=#wl:hostile,tag=!wl.pet,distance=..3.5] run damage @s 30 wl:blast
execute as @a[distance=..2.5,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run damage @s 5 wl:blast
function wl:dev/gone_mine
