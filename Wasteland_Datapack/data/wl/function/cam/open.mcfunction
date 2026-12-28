# the monitor, tapped by wl.who
execute if entity @a[tag=wl.who,limit=1,tag=wl.remote] run return 0
scoreboard players operation #net wl.v = @s wl.net
scoreboard players set #n wl.v 0
execute as @e[type=minecraft:item_display,tag=wl.d_camera,tag=wl.on,distance=..64] if score @s wl.net = #net wl.v run scoreboard players add #n wl.v 1
execute if score #n wl.v matches 0 run return run title @a[tag=wl.who] actionbar {"text": "No camera on these cables. Connect one, it needs 2 W", "color": "yellow"}
playsound minecraft:block.lever.click player @a ~ ~ ~ .6 1.6
execute as @a[tag=wl.who,limit=1] at @s run function wl:cam/begin
