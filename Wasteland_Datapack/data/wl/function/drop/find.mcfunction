# how far and which way it is from here
execute store result score #dx wl.v run data get entity @s Pos[0]
execute store result score #dz wl.v run data get entity @s Pos[2]
scoreboard players operation #dx wl.v *= #-1 wl.v
scoreboard players operation #dz wl.v *= #-1 wl.v
scoreboard players operation #dx wl.v += #drop_x wl.v
scoreboard players operation #dz wl.v += #drop_z wl.v
data modify storage wl:raid d.ew set value ""
data modify storage wl:raid d.ns set value ""
scoreboard players operation #ax wl.v = #dx wl.v
execute if score #ax wl.v matches ..-1 run scoreboard players operation #ax wl.v *= #-1 wl.v
scoreboard players operation #az wl.v = #dz wl.v
execute if score #az wl.v matches ..-1 run scoreboard players operation #az wl.v *= #-1 wl.v
scoreboard players operation #far wl.v = #ax wl.v
scoreboard players operation #far wl.v > #az wl.v
scoreboard players operation #lo wl.v = #ax wl.v
scoreboard players operation #lo wl.v < #az wl.v
# one side matters only if it is at least four tenths of the other
scoreboard players operation #q wl.v = #far wl.v
scoreboard players operation #q wl.v *= #4 wl.v
scoreboard players operation #q wl.v /= #10 wl.v
execute if score #dx wl.v matches 1.. if score #ax wl.v >= #q wl.v run data modify storage wl:raid d.ew set value "east"
execute if score #dx wl.v matches ..-1 if score #ax wl.v >= #q wl.v run data modify storage wl:raid d.ew set value "west"
execute if score #dz wl.v matches 1.. if score #az wl.v >= #q wl.v run data modify storage wl:raid d.ns set value "south"
execute if score #dz wl.v matches ..-1 if score #az wl.v >= #q wl.v run data modify storage wl:raid d.ns set value "north"
scoreboard players operation #lo wl.v *= #4 wl.v
scoreboard players operation #lo wl.v /= #10 wl.v
scoreboard players operation #far wl.v += #lo wl.v
scoreboard players add #far wl.v 5
scoreboard players operation #far wl.v /= #10 wl.v
scoreboard players operation #far wl.v *= #10 wl.v
