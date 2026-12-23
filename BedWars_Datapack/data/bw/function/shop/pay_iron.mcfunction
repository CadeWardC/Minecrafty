scoreboard players set #ok bw.v 0
execute store result score #have bw.v run clear @s iron_ingot 0
execute if score #have bw.v < #cost bw.v run return run function bw:shop/poor
execute store result storage bw:tmp pay.n int 1 run scoreboard players get #cost bw.v
function bw:shop/take_iron with storage bw:tmp pay
scoreboard players set #ok bw.v 1
playsound block.note_block.pling player @s ~ ~ ~ 1 1.8
