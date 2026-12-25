scoreboard players set #max wl.v 700
scoreboard players set #accel wl.v 8
scoreboard players set #jerk wl.v 1
scoreboard players set #brake wl.v 32
scoreboard players set #rate wl.v 34
scoreboard players set #swing wl.v 5
scoreboard players set #ram wl.v 44
scoreboard players set #full wl.v 300
scoreboard players set #weak wl.v 75
scoreboard players set #tank wl.v 3400000
scoreboard players set #can wl.v 850000
scoreboard players set #soft wl.v 16
scoreboard players set #hurts wl.v 450
scoreboard players set #free wl.v 350
execute if entity @s[tag=wl.u_armor_plates] run function wl:car/plated
execute if entity @s[tag=wl.u_spiked_ram] run function wl:car/rammer
