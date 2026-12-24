setblock ~ ~ ~ minecraft:air destroy
kill @e[type=minecraft:item,distance=..2,limit=1,sort=nearest,nbt={Item:{id:"minecraft:waxed_weathered_copper_grate"}}]
function wl:power/gone
playsound minecraft:entity.zombie.break_wooden_door hostile @a ~ ~ ~ 1 .8
kill @s
