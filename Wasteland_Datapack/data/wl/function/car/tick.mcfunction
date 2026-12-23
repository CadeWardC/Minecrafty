execute as @e[type=minecraft:marker,tag=wl.put_car] at @s run function wl:car/place
execute as @e[type=minecraft:interaction,tag=wl.carbox] at @s run function wl:car/box
execute as @e[type=minecraft:pig,tag=wl.car,tag=wl.awake] at @s run function wl:car/drive
execute as @a[scores={wl.quit=1..}] run function wl:car/rejoin
execute as @a[tag=wl.ride] at @s run function wl:car/rider
execute as @a[tag=wl.chute,nbt={OnGround:1b}] run function wl:car/landed
execute if score #tick wl.v matches 3 run function wl:car/half
execute if score #tick wl.v matches 13 run function wl:car/half
