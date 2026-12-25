execute store result score #n wl.v run random value 3..4
execute store result storage wl:mob b.yaw int 1 run random value 0..359
function wl:beast/dogs_at with storage wl:mob b
execute at @s run playsound minecraft:entity.wolf.growl hostile @s ~ ~ ~ 1 .6
