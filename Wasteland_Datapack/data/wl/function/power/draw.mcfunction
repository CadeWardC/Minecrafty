scoreboard players add #cable wl.v 1
scoreboard players operation #cid wl.v = #cable wl.v
scoreboard players set #1000 wl.v 1000
scoreboard players set #-1 wl.v -1
function wl:power/hook_a
execute as @e[type=minecraft:item_display,tag=wl.other,limit=1] run function wl:power/hook_b
execute store result score #dx wl.v run data get entity @e[type=minecraft:item_display,tag=wl.other,limit=1] Pos[0] 1
execute store result score #o wl.v run data get entity @s Pos[0] 1
scoreboard players operation #dx wl.v -= #o wl.v
scoreboard players operation #dx wl.v *= #1000 wl.v
scoreboard players operation #ax wl.v = #dx wl.v
execute if score #ax wl.v matches ..-1 run scoreboard players operation #ax wl.v *= #-1 wl.v
execute store result score #dy wl.v run data get entity @e[type=minecraft:item_display,tag=wl.other,limit=1] Pos[1] 1
execute store result score #o wl.v run data get entity @s Pos[1] 1
scoreboard players operation #dy wl.v -= #o wl.v
scoreboard players operation #dy wl.v *= #1000 wl.v
scoreboard players operation #ay wl.v = #dy wl.v
execute if score #ay wl.v matches ..-1 run scoreboard players operation #ay wl.v *= #-1 wl.v
execute store result score #dz wl.v run data get entity @e[type=minecraft:item_display,tag=wl.other,limit=1] Pos[2] 1
execute store result score #o wl.v run data get entity @s Pos[2] 1
scoreboard players operation #dz wl.v -= #o wl.v
scoreboard players operation #dz wl.v *= #1000 wl.v
scoreboard players operation #az wl.v = #dz wl.v
execute if score #az wl.v matches ..-1 run scoreboard players operation #az wl.v *= #-1 wl.v
# the middle hangs through a little, more on a wide one
scoreboard players operation #sag wl.v = #ax wl.v
scoreboard players operation #sag wl.v > #az wl.v
scoreboard players operation #o wl.v = #ax wl.v
scoreboard players operation #o wl.v < #az wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #o wl.v *= #k wl.v
scoreboard players set #k wl.v 10
scoreboard players operation #o wl.v /= #k wl.v
scoreboard players operation #sag wl.v += #o wl.v
scoreboard players set #k wl.v 20
execute if score #zip wl.v matches 1 run scoreboard players set #k wl.v 100
scoreboard players operation #sag wl.v /= #k wl.v
scoreboard players operation #dy wl.v += #hb wl.v
scoreboard players operation #dy wl.v -= #ha wl.v
data modify storage wl:pw p set value {xx:1,xz:0,yy:1,yz:0}
execute if score #az wl.v >= #ax wl.v if score #az wl.v >= #ay wl.v if score #dz wl.v matches ..-1 run data modify storage wl:pw p.xx set value -1
execute if score #ax wl.v > #az wl.v if score #ax wl.v >= #ay wl.v run data modify storage wl:pw p merge value {xx:0,xz:-1}
execute if score #ax wl.v > #az wl.v if score #ax wl.v >= #ay wl.v if score #dx wl.v matches ..-1 run data modify storage wl:pw p.xz set value 1
execute if score #ay wl.v > #az wl.v if score #ay wl.v > #ax wl.v run data modify storage wl:pw p merge value {xx:1,xz:0,yy:0,yz:-1}
execute if score #ay wl.v > #az wl.v if score #ay wl.v > #ax wl.v if score #dy wl.v matches ..-1 run data modify storage wl:pw p.yz set value 1
scoreboard players set #vx wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #dx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #vx wl.v += #t wl.v
scoreboard players set #vz wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #dz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #vz wl.v += #t wl.v
scoreboard players set #vy wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #dy wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #vy wl.v += #t wl.v
scoreboard players set #k wl.v -750
scoreboard players operation #t wl.v = #sag wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1000
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #vy wl.v += #t wl.v
scoreboard players set #mx wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #dx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 8
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mx wl.v += #t wl.v
scoreboard players set #mz wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #dz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 8
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mz wl.v += #t wl.v
scoreboard players set #my wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #dy wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 8
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #my wl.v += #t wl.v
scoreboard players set #k wl.v -375
scoreboard players operation #t wl.v = #sag wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1000
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #my wl.v += #t wl.v
scoreboard players operation #my wl.v += #ha wl.v
execute store result storage wl:pw p.vx double 0.001 run scoreboard players get #vx wl.v
execute store result storage wl:pw p.vy double 0.001 run scoreboard players get #vy wl.v
execute store result storage wl:pw p.vz double 0.001 run scoreboard players get #vz wl.v
execute store result storage wl:pw p.mx double 0.001 run scoreboard players get #mx wl.v
execute store result storage wl:pw p.my double 0.001 run scoreboard players get #my wl.v
execute store result storage wl:pw p.mz double 0.001 run scoreboard players get #mz wl.v
execute positioned ~ ~-.5 ~ run function wl:power/piece with storage wl:pw p
scoreboard players set #mxa wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #mx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mxa wl.v += #t wl.v
scoreboard players set #k wl.v -1
scoreboard players operation #t wl.v = #vx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mxa wl.v += #t wl.v
scoreboard players set #mya wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #my wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mya wl.v += #t wl.v
scoreboard players set #k wl.v -1
scoreboard players operation #t wl.v = #vy wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mya wl.v += #t wl.v
scoreboard players set #mza wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #mz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mza wl.v += #t wl.v
scoreboard players set #k wl.v -1
scoreboard players operation #t wl.v = #vz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mza wl.v += #t wl.v
execute store result storage wl:pw p.bx double 0.001 run scoreboard players get #mxa wl.v
execute store result storage wl:pw p.by double 0.001 run scoreboard players get #mya wl.v
execute store result storage wl:pw p.bz double 0.001 run scoreboard players get #mza wl.v
execute positioned ~ ~-.5 ~ run function wl:power/bait with storage wl:pw p
scoreboard players set #mxb wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #mx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mxb wl.v += #t wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #vx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mxb wl.v += #t wl.v
scoreboard players set #myb wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #my wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #myb wl.v += #t wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #vy wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #myb wl.v += #t wl.v
scoreboard players set #mzb wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #mz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mzb wl.v += #t wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #vz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mzb wl.v += #t wl.v
execute store result storage wl:pw p.bx double 0.001 run scoreboard players get #mxb wl.v
execute store result storage wl:pw p.by double 0.001 run scoreboard players get #myb wl.v
execute store result storage wl:pw p.bz double 0.001 run scoreboard players get #mzb wl.v
execute positioned ~ ~-.5 ~ run function wl:power/bait with storage wl:pw p
scoreboard players set #vx wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #dx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #vx wl.v += #t wl.v
scoreboard players set #vz wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #dz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #vz wl.v += #t wl.v
scoreboard players set #vy wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #dy wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #vy wl.v += #t wl.v
scoreboard players set #k wl.v -250
scoreboard players operation #t wl.v = #sag wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1000
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #vy wl.v += #t wl.v
scoreboard players set #mx wl.v 0
scoreboard players set #k wl.v 3
scoreboard players operation #t wl.v = #dx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 8
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mx wl.v += #t wl.v
scoreboard players set #mz wl.v 0
scoreboard players set #k wl.v 3
scoreboard players operation #t wl.v = #dz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 8
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mz wl.v += #t wl.v
scoreboard players set #my wl.v 0
scoreboard players set #k wl.v 3
scoreboard players operation #t wl.v = #dy wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 8
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #my wl.v += #t wl.v
scoreboard players set #k wl.v -875
scoreboard players operation #t wl.v = #sag wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1000
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #my wl.v += #t wl.v
scoreboard players operation #my wl.v += #ha wl.v
execute store result storage wl:pw p.vx double 0.001 run scoreboard players get #vx wl.v
execute store result storage wl:pw p.vy double 0.001 run scoreboard players get #vy wl.v
execute store result storage wl:pw p.vz double 0.001 run scoreboard players get #vz wl.v
execute store result storage wl:pw p.mx double 0.001 run scoreboard players get #mx wl.v
execute store result storage wl:pw p.my double 0.001 run scoreboard players get #my wl.v
execute store result storage wl:pw p.mz double 0.001 run scoreboard players get #mz wl.v
execute positioned ~ ~-.5 ~ run function wl:power/piece with storage wl:pw p
scoreboard players set #mxa wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #mx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mxa wl.v += #t wl.v
scoreboard players set #k wl.v -1
scoreboard players operation #t wl.v = #vx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mxa wl.v += #t wl.v
scoreboard players set #mya wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #my wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mya wl.v += #t wl.v
scoreboard players set #k wl.v -1
scoreboard players operation #t wl.v = #vy wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mya wl.v += #t wl.v
scoreboard players set #mza wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #mz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mza wl.v += #t wl.v
scoreboard players set #k wl.v -1
scoreboard players operation #t wl.v = #vz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mza wl.v += #t wl.v
execute store result storage wl:pw p.bx double 0.001 run scoreboard players get #mxa wl.v
execute store result storage wl:pw p.by double 0.001 run scoreboard players get #mya wl.v
execute store result storage wl:pw p.bz double 0.001 run scoreboard players get #mza wl.v
execute positioned ~ ~-.5 ~ run function wl:power/bait with storage wl:pw p
scoreboard players set #mxb wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #mx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mxb wl.v += #t wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #vx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mxb wl.v += #t wl.v
scoreboard players set #myb wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #my wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #myb wl.v += #t wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #vy wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #myb wl.v += #t wl.v
scoreboard players set #mzb wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #mz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mzb wl.v += #t wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #vz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mzb wl.v += #t wl.v
execute store result storage wl:pw p.bx double 0.001 run scoreboard players get #mxb wl.v
execute store result storage wl:pw p.by double 0.001 run scoreboard players get #myb wl.v
execute store result storage wl:pw p.bz double 0.001 run scoreboard players get #mzb wl.v
execute positioned ~ ~-.5 ~ run function wl:power/bait with storage wl:pw p
scoreboard players set #vx wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #dx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #vx wl.v += #t wl.v
scoreboard players set #vz wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #dz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #vz wl.v += #t wl.v
scoreboard players set #vy wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #dy wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #vy wl.v += #t wl.v
scoreboard players set #k wl.v 250
scoreboard players operation #t wl.v = #sag wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1000
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #vy wl.v += #t wl.v
scoreboard players set #mx wl.v 0
scoreboard players set #k wl.v 5
scoreboard players operation #t wl.v = #dx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 8
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mx wl.v += #t wl.v
scoreboard players set #mz wl.v 0
scoreboard players set #k wl.v 5
scoreboard players operation #t wl.v = #dz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 8
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mz wl.v += #t wl.v
scoreboard players set #my wl.v 0
scoreboard players set #k wl.v 5
scoreboard players operation #t wl.v = #dy wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 8
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #my wl.v += #t wl.v
scoreboard players set #k wl.v -875
scoreboard players operation #t wl.v = #sag wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1000
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #my wl.v += #t wl.v
scoreboard players operation #my wl.v += #ha wl.v
execute store result storage wl:pw p.vx double 0.001 run scoreboard players get #vx wl.v
execute store result storage wl:pw p.vy double 0.001 run scoreboard players get #vy wl.v
execute store result storage wl:pw p.vz double 0.001 run scoreboard players get #vz wl.v
execute store result storage wl:pw p.mx double 0.001 run scoreboard players get #mx wl.v
execute store result storage wl:pw p.my double 0.001 run scoreboard players get #my wl.v
execute store result storage wl:pw p.mz double 0.001 run scoreboard players get #mz wl.v
execute positioned ~ ~-.5 ~ run function wl:power/piece with storage wl:pw p
scoreboard players set #mxa wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #mx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mxa wl.v += #t wl.v
scoreboard players set #k wl.v -1
scoreboard players operation #t wl.v = #vx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mxa wl.v += #t wl.v
scoreboard players set #mya wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #my wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mya wl.v += #t wl.v
scoreboard players set #k wl.v -1
scoreboard players operation #t wl.v = #vy wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mya wl.v += #t wl.v
scoreboard players set #mza wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #mz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mza wl.v += #t wl.v
scoreboard players set #k wl.v -1
scoreboard players operation #t wl.v = #vz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mza wl.v += #t wl.v
execute store result storage wl:pw p.bx double 0.001 run scoreboard players get #mxa wl.v
execute store result storage wl:pw p.by double 0.001 run scoreboard players get #mya wl.v
execute store result storage wl:pw p.bz double 0.001 run scoreboard players get #mza wl.v
execute positioned ~ ~-.5 ~ run function wl:power/bait with storage wl:pw p
scoreboard players set #mxb wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #mx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mxb wl.v += #t wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #vx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mxb wl.v += #t wl.v
scoreboard players set #myb wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #my wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #myb wl.v += #t wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #vy wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #myb wl.v += #t wl.v
scoreboard players set #mzb wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #mz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mzb wl.v += #t wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #vz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mzb wl.v += #t wl.v
execute store result storage wl:pw p.bx double 0.001 run scoreboard players get #mxb wl.v
execute store result storage wl:pw p.by double 0.001 run scoreboard players get #myb wl.v
execute store result storage wl:pw p.bz double 0.001 run scoreboard players get #mzb wl.v
execute positioned ~ ~-.5 ~ run function wl:power/bait with storage wl:pw p
scoreboard players set #vx wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #dx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #vx wl.v += #t wl.v
scoreboard players set #vz wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #dz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #vz wl.v += #t wl.v
scoreboard players set #vy wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #dy wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #vy wl.v += #t wl.v
scoreboard players set #k wl.v 750
scoreboard players operation #t wl.v = #sag wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1000
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #vy wl.v += #t wl.v
scoreboard players set #mx wl.v 0
scoreboard players set #k wl.v 7
scoreboard players operation #t wl.v = #dx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 8
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mx wl.v += #t wl.v
scoreboard players set #mz wl.v 0
scoreboard players set #k wl.v 7
scoreboard players operation #t wl.v = #dz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 8
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mz wl.v += #t wl.v
scoreboard players set #my wl.v 0
scoreboard players set #k wl.v 7
scoreboard players operation #t wl.v = #dy wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 8
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #my wl.v += #t wl.v
scoreboard players set #k wl.v -375
scoreboard players operation #t wl.v = #sag wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1000
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #my wl.v += #t wl.v
scoreboard players operation #my wl.v += #ha wl.v
execute store result storage wl:pw p.vx double 0.001 run scoreboard players get #vx wl.v
execute store result storage wl:pw p.vy double 0.001 run scoreboard players get #vy wl.v
execute store result storage wl:pw p.vz double 0.001 run scoreboard players get #vz wl.v
execute store result storage wl:pw p.mx double 0.001 run scoreboard players get #mx wl.v
execute store result storage wl:pw p.my double 0.001 run scoreboard players get #my wl.v
execute store result storage wl:pw p.mz double 0.001 run scoreboard players get #mz wl.v
execute positioned ~ ~-.5 ~ run function wl:power/piece with storage wl:pw p
scoreboard players set #mxa wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #mx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mxa wl.v += #t wl.v
scoreboard players set #k wl.v -1
scoreboard players operation #t wl.v = #vx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mxa wl.v += #t wl.v
scoreboard players set #mya wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #my wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mya wl.v += #t wl.v
scoreboard players set #k wl.v -1
scoreboard players operation #t wl.v = #vy wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mya wl.v += #t wl.v
scoreboard players set #mza wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #mz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mza wl.v += #t wl.v
scoreboard players set #k wl.v -1
scoreboard players operation #t wl.v = #vz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mza wl.v += #t wl.v
execute store result storage wl:pw p.bx double 0.001 run scoreboard players get #mxa wl.v
execute store result storage wl:pw p.by double 0.001 run scoreboard players get #mya wl.v
execute store result storage wl:pw p.bz double 0.001 run scoreboard players get #mza wl.v
execute positioned ~ ~-.5 ~ run function wl:power/bait with storage wl:pw p
scoreboard players set #mxb wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #mx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mxb wl.v += #t wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #vx wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mxb wl.v += #t wl.v
scoreboard players set #myb wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #my wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #myb wl.v += #t wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #vy wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #myb wl.v += #t wl.v
scoreboard players set #mzb wl.v 0
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #mz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mzb wl.v += #t wl.v
scoreboard players set #k wl.v 1
scoreboard players operation #t wl.v = #vz wl.v
scoreboard players operation #t wl.v *= #k wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #mzb wl.v += #t wl.v
execute store result storage wl:pw p.bx double 0.001 run scoreboard players get #mxb wl.v
execute store result storage wl:pw p.by double 0.001 run scoreboard players get #myb wl.v
execute store result storage wl:pw p.bz double 0.001 run scoreboard players get #mzb wl.v
execute positioned ~ ~-.5 ~ run function wl:power/bait with storage wl:pw p
# an end at both machines, each knows the way to the other
execute as @e[type=minecraft:item_display,tag=wl.other,limit=1] run function wl:power/where
summon minecraft:marker ~ ~ ~ {Tags:["wl.cab","wl.end","wl.main","wl.fresh"]}
data modify entity @e[type=minecraft:marker,tag=wl.fresh,distance=..0.1,limit=1] data set from storage wl:pw e
scoreboard players operation @e[type=minecraft:marker,tag=wl.fresh,distance=..0.1] wl.to = #from wl.v
function wl:power/where
execute at @e[type=minecraft:item_display,tag=wl.other,limit=1] run summon minecraft:marker ~ ~ ~ {Tags:["wl.cab","wl.end","wl.fresh","wl.far"]}
data modify entity @e[type=minecraft:marker,tag=wl.far,limit=1] data set from storage wl:pw e
scoreboard players operation @e[type=minecraft:marker,tag=wl.far] wl.to = @s wl.id
tag @e[type=minecraft:marker,tag=wl.far] remove wl.far
scoreboard players set @e[type=minecraft:marker,tag=wl.main,tag=wl.fresh] wl.bites 0
scoreboard players operation @e[type=minecraft:marker,tag=wl.fresh] wl.id = #cid wl.v
scoreboard players operation @e[type=minecraft:item_display,tag=wl.fresh] wl.id = #cid wl.v
execute if score #zip wl.v matches 1 run function wl:zip/turn
tag @e[type=minecraft:marker,tag=wl.fresh] remove wl.fresh
tag @e[type=minecraft:item_display,tag=wl.fresh] remove wl.fresh
