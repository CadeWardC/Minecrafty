scoreboard players set #max wl.v 950
scoreboard players set #accel wl.v 13
scoreboard players set #jerk wl.v 2
scoreboard players set #brake wl.v 40
scoreboard players set #rate wl.v 48
scoreboard players set #swing wl.v 8
scoreboard players set #ram wl.v 24
scoreboard players set #full wl.v 150
scoreboard players set #weak wl.v 37
scoreboard players set #tank wl.v 2400000
scoreboard players set #can wl.v 1200000
scoreboard players set #soft wl.v 16
scoreboard players set #hurts wl.v 450
scoreboard players set #free wl.v 350
execute if entity @s[tag=wl.u_armor_plates] run function wl:car/plated
execute if entity @s[tag=wl.u_spiked_ram] run function wl:car/rammer
