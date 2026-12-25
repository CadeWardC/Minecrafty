scoreboard players set #taken wl.v 0
execute on passengers run scoreboard players set #taken wl.v 1
execute if score #taken wl.v matches 1 run return 0
execute store success score #sat wl.v run ride @a[tag=wl.who,limit=1] mount @s
execute if score #sat wl.v matches 1 run tag @a[tag=wl.who] add wl.ride
execute if score #sat wl.v matches 1 if entity @e[type=minecraft:pig,tag=wl.me,tag=wl.ev,distance=..8] run tag @a[tag=wl.who] add wl.hush
execute if score #sat wl.v matches 1 if entity @s[tag=wl.seat0] run function wl:car/hint
execute if score #sat wl.v matches 1 run scoreboard players set @a[tag=wl.who] wl.hint 50
execute if score #sat wl.v matches 1 run function wl:car/zoom
