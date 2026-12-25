$execute store result score #n wl.v run clear @s minecraft:gunpowder $(n)
execute if score #n wl.v matches ..0 run return 0
execute if score #m wl.v matches ..0 run item replace block ~ ~ ~ container.23 with minecraft:gunpowder
scoreboard players operation #n wl.v += #m wl.v
function wl:ui/count {c:23}
