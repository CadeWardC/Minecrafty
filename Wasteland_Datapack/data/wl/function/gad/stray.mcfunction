scoreboard players set #ok wl.v 0
scoreboard players operation #p wl.v = @s wl.pid
execute as @a[tag=wl.remote] if score @s wl.pid = #p wl.v run scoreboard players set #ok wl.v 1
execute if score #ok wl.v matches 0 run function wl:gad/away
