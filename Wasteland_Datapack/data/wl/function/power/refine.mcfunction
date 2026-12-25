scoreboard players add @s wl.busy 1
particle minecraft:campfire_cosy_smoke ~.25 ~1.2 ~ 0 0 0 .005 1
playsound minecraft:block.blastfurnace.fire_crackle block @a ~ ~ ~ .7 .7
execute if score @s wl.busy matches ..7 run return 0
scoreboard players set @s wl.busy 0
function wl:power/out_6
