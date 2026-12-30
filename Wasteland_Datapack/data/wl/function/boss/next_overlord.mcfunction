scoreboard players add @s wl.mv 1
execute if score @s wl.mv matches 6.. run scoreboard players set @s wl.mv 1
scoreboard players set @s wl.pw 1
execute if score @s wl.mv matches 1 run return run function wl:boss/try_slam {wait:6}
execute if score @s wl.mv matches 2 run return run function wl:boss/try_storm {wait:6}
execute if score @s wl.mv matches 3 run return run function wl:boss/try_hook {wait:6}
execute if score @s wl.mv matches 4 run return run function wl:boss/try_births {wait:6}
execute if score @s wl.mv matches 5 run return run function wl:boss/try_charge {wait:6}
