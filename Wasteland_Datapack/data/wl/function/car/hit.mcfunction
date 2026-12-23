scoreboard players set #ok wl.v 0
$execute if entity @a[tag=wl.driver] store success score #ok wl.v run damage @s $(n) wl:ram by @a[tag=wl.driver,limit=1]
$execute unless entity @a[tag=wl.driver] store success score #ok wl.v run damage @s $(n) wl:ram
execute if score #ok wl.v matches 0 run return 0
playsound wl:ram block @a ~ ~ ~ 1.2
particle minecraft:damage_indicator ~ ~1 ~ .3 .3 .3 .2 4
execute if entity @s[tag=wl.tank] run scoreboard players set #slow wl.v 45
execute if entity @s[tag=wl.tank] run return run scoreboard players add #cost wl.v 12
data modify entity @s Motion set from storage wl:car r.v
scoreboard players add #cost wl.v 1
execute if score #slow wl.v matches 50.. run scoreboard players remove #slow wl.v 6
