execute as @e[type=minecraft:item_display,tag=wl.posthead,distance=..1.2,limit=1] at @s run rotate @s facing entity @a[tag=wl.prey,limit=1] eyes
particle minecraft:smoke ^ ^ ^1 .03 .03 .03 .01 3
playsound wl:turret hostile @a ~ ~ ~ 1.6 .8
execute store result score #r wl.v run random value 1..100
execute if score #r wl.v matches ..50 run return run damage @a[tag=wl.prey,limit=1] 1 wl:raid by @s
execute at @a[tag=wl.prey,limit=1] run playsound minecraft:block.stone.hit hostile @a ~ ~ ~ .5 1.8
