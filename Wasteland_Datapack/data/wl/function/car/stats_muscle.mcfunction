scoreboard players set #max wl.v 1100
scoreboard players set #accel wl.v 16
scoreboard players set #jerk wl.v 2
scoreboard players set #brake wl.v 42
scoreboard players set #rate wl.v 42
scoreboard players set #swing wl.v 7
scoreboard players set #ram wl.v 34
scoreboard players set #full wl.v 220
scoreboard players set #weak wl.v 55
scoreboard players set #tank wl.v 2700000
scoreboard players set #can wl.v 900000
scoreboard players set #soft wl.v 16
scoreboard players set #hurts wl.v 450
scoreboard players set #free wl.v 350
execute if entity @s[tag=wl.u_armor_plates] run function wl:car/plated
execute if entity @s[tag=wl.u_spiked_ram] run function wl:car/rammer
