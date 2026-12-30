scoreboard players enable @a wl.slow_aim
execute as @a[scores={wl.slow_aim=1..}] run function wl:gun/slow_switch
scoreboard players set @a[scores={wl.slw=1,wl.aim=0}] wl.slw 0
execute as @a[scores={wl.slow=1,wl.aim=1}] unless items entity @s weapon.mainhand minecraft:spyglass at @s run function wl:gun/slow
