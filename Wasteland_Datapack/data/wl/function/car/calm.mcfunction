scoreboard players set #t wl.v 0
execute if score #to wl.v matches 51.. run scoreboard players set #t wl.v -50
execute if score #to wl.v matches ..-51 run scoreboard players set #t wl.v 50
execute if score #t wl.v matches 0 run scoreboard players set #to wl.v 0
scoreboard players operation #to wl.v += #t wl.v
