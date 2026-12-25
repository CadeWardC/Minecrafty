execute at @e[type=minecraft:pig,tag=wl.my,limit=1] run summon minecraft:item_display ~ ~.2 ~ {Tags:["wl.rcb"]}
scoreboard players operation @e[type=minecraft:item_display,tag=wl.rcb] wl.pid = @s wl.pid
execute unless score @s wl.gm matches 1 if items entity @s weapon.mainhand minecraft:music_disc_5[minecraft:custom_data~{wl:"rc_car"}] run item replace entity @s weapon.mainhand with minecraft:air
scoreboard players set @s wl.gad 4
scoreboard players set @s wl.gt 0
# you still see it for a moment, from a little above
data remove entity @e[type=minecraft:item_display,tag=wl.my,limit=1] item
execute as @e[type=minecraft:item_display,tag=wl.my,limit=1] at @s positioned ^ ^1.4 ^-1.8 if block ~ ~ ~ #wl:bullet_pass run tp @s ~ ~ ~ ~ 25
execute as @e[type=minecraft:pig,tag=wl.my,limit=1] run function wl:gad/away
execute as @e[type=minecraft:item_display,tag=wl.rcb,limit=1] at @s run function wl:bomb/land_rc_car
