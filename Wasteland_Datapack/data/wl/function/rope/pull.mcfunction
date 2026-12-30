scoreboard players set @a[tag=wl.rp] wl.held 3
scoreboard players set @e[type=minecraft:zombie,tag=wl.rz] wl.held 3
scoreboard players remove @s wl.len 55
execute if score @s wl.len matches ..2400 run scoreboard players set @s wl.len 2400
execute store result storage wl:mob r.a double .001 run scoreboard players get @s wl.len
scoreboard players operation #q wl.v = @s wl.len
scoreboard players add #q wl.v 1500
execute store result storage wl:mob r.b double .001 run scoreboard players get #q wl.v
function wl:rope/reach with storage wl:mob r
execute as @e[type=minecraft:zombie,tag=wl.rz,limit=1] at @s facing entity @a[tag=wl.rp,limit=1] feet run rotate @s ~ ~
# the rope itself: one long box, stretched from the zombie's hand to the player's hip
execute as @e[type=minecraft:zombie,tag=wl.rz,limit=1] run function wl:rope/from
execute as @a[tag=wl.rp,limit=1] run function wl:rope/to
execute at @e[type=minecraft:zombie,tag=wl.rz,limit=1] run tp @s ~ ~1.2 ~ 0 0
function wl:rope/line with storage wl:mob l
