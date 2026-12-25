setblock ~ ~ ~ minecraft:air destroy
kill @e[type=minecraft:item,distance=..2,limit=1,sort=nearest,nbt={Item:{id:"minecraft:barrel"}}]
execute positioned ~ ~.8 ~ run kill @e[type=minecraft:item_display,tag=wl.head,distance=..0.4]
function wl:power/gone
playsound minecraft:entity.zombie.break_wooden_door hostile @a ~ ~ ~ 1 .8
kill @s
