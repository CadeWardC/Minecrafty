execute store result score #n bw.v run clear @s * 0
execute if score #n bw.v matches 1.. run return run tellraw @s {text:"Empty your inventory before spectating.",color:"red"}
function bw:player/spectate
