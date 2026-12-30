scoreboard players add @s wl.mv 1
execute if score @s wl.mv matches 4.. run scoreboard players set @s wl.mv 1
scoreboard players set @s wl.pw 1
execute if score @s wl.mv matches 1 run return run function wl:boss/try_storm {wait:7}
execute if score @s wl.mv matches 2 run return run function wl:boss/try_blink {wait:7}
execute if score @s wl.mv matches 3 run return run function wl:boss/try_births {wait:7}
