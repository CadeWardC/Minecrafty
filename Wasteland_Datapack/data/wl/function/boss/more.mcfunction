scoreboard players remove #n wl.v 1
loot spawn ~ ~1 ~ loot wl:cache/boss_one
execute if score #n wl.v matches 1.. run function wl:boss/more
