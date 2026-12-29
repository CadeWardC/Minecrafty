scoreboard players remove @s[scores={wl.rmbt=1..}] wl.rmbt 1
# nothing for a while and then something again: that is a new press
execute if score @s wl.rmb matches 1.. unless score @s wl.rmbt matches 5.. run function wl:gun/press_again
execute if score @s wl.rmb matches 1.. run scoreboard players set @s wl.rmbt 12
scoreboard players set @s wl.rmb 0
execute unless score @s wl.rmbt matches 1.. run function wl:gun/to_gun
