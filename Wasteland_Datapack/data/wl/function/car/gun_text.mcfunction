data modify storage wl:car h.gt set value ""
data modify storage wl:car h.gn set value ""
data modify storage wl:car h.gc set value "white"
execute if entity @s[tag=!wl.u_roof_gun] run return 0
data modify storage wl:car h.gt set value "    Gun "
execute store result storage wl:car h.gn int 1 run scoreboard players get @s wl.rounds
execute unless score @s wl.rounds matches 1.. run data modify storage wl:car h.gc set value "red"
