tag @s add wl.rammed
function wl:boss/hit with storage wl:boss d
effect give @s minecraft:levitation 1 6 true
playsound minecraft:entity.player.attack.knockback hostile @a ~ ~ ~ 2 .6
