setblock ~ ~ ~ minecraft:air destroy
kill @e[type=minecraft:item,distance=..2,limit=1,sort=nearest,nbt={Item:{id:"minecraft:petrified_oak_slab"}}]
function wl:power/gone
playsound minecraft:entity.zombie.break_wooden_door hostile @a ~ ~ ~ 1 .8
kill @s
