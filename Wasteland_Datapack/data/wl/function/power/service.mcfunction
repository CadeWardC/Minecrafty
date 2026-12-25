function wl:car/stats
scoreboard players set #a wl.v 0
execute if score @s wl.hp < #full wl.v run scoreboard players set #a wl.v 1
execute if score #gas wl.v matches 1.. if entity @s[tag=!wl.ev] if score @s wl.fuel < #tank wl.v run scoreboard players add #a wl.v 2
execute if score #a wl.v matches 0 run return 0
scoreboard players set #lifted wl.v 1
execute if score #a wl.v matches 1 run function wl:power/mend
execute if score #a wl.v matches 3 run function wl:power/mend
execute if score #a wl.v matches 2.. run function wl:power/pump
