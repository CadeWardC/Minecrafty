scoreboard players operation #c bw.v = @s bw.menu
scoreboard players set @s bw.menu 0
execute if score #c bw.v matches 10..39 if entity @a[tag=bw.host] unless entity @s[tag=bw.host] run return run tellraw @s {text:"Only the host can do that.",color:"red"}
execute if score #c bw.v matches 10..29 unless score #state bw.v matches 0 run return run tellraw @s {text:"You can't change settings during a match.",color:"red"}
execute if score #c bw.v matches 32..39 unless score #state bw.v matches 0 run return run tellraw @s {text:"You can't change settings during a match.",color:"red"}
execute if score #c bw.v matches 1 run return run function bw:menu/open
execute if score #c bw.v matches 41 run return run function bw:menu/maps
# The host (or anyone, while no host is online) brings every player along. Players inside a match only get the usual message
execute if score #c bw.v matches 2 if entity @s[tag=bw.in] unless score @s bw.state matches 0 run return run function bw:menu/join
execute if score #c bw.v matches 2 if entity @s[tag=bw.host] run return run function bw:lobby
execute if score #c bw.v matches 2 unless entity @a[tag=bw.host] run return run function bw:lobby
execute if score #c bw.v matches 2 run return run function bw:menu/join
execute if score #c bw.v matches 3 if entity @s[tag=bw.host] run return run function bw:leave
execute if score #c bw.v matches 3 run return run function bw:player/leave
execute if score #c bw.v matches 5 run return run function bw:player/leave
execute if score #c bw.v matches 4 run return run function bw:menu/join_now
execute if score #c bw.v matches 30 run return run function bw:start/begin
execute if score #c bw.v matches 31 run return run function bw:reset
execute if score #c bw.v matches 40 run return run function bw:menu/help
execute if score #c bw.v matches 50 run return run function bw:menu/team
execute if score #c bw.v matches 70 if score #state bw.v matches 3 unless score @s bw.state matches 1..2 run return run function bw:menu/spectate
execute if score #c bw.v matches 70 run return run tellraw @s {text:"There is no match to watch right now.",color:"red"}
execute if score #c bw.v matches 100..116 run return run function bw:menu/pref
execute if score #c bw.v matches 10 run scoreboard players set #size bw.v 1
execute if score #c bw.v matches 11 run scoreboard players set #size bw.v 2
execute if score #c bw.v matches 12 run scoreboard players set #size bw.v 3
execute if score #c bw.v matches 13 run scoreboard players set #size bw.v 4
execute if score #c bw.v matches 20 run data modify storage bw:cfg pick set value "sakura"
execute if score #c bw.v matches 21 run data modify storage bw:cfg pick set value "frost"
execute if score #c bw.v matches 22 run data modify storage bw:cfg pick set value "inferno"
execute if score #c bw.v matches 23 run data modify storage bw:cfg pick set value "desert"
execute if score #c bw.v matches 24 run data modify storage bw:cfg pick set value "lagoon"
execute if score #c bw.v matches 25 run data modify storage bw:cfg pick set value "random"
execute if score #c bw.v matches 32 run data modify storage bw:cfg lpick set value "classic"
execute if score #c bw.v matches 33 run data modify storage bw:cfg lpick set value "path"
execute if score #c bw.v matches 34 run data modify storage bw:cfg lpick set value "rush"
execute if score #c bw.v matches 35 run data modify storage bw:cfg lpick set value "neighbors"
execute if score #c bw.v matches 36 run data modify storage bw:cfg lpick set value "far"
execute if score #c bw.v matches 37 run data modify storage bw:cfg lpick set value "random"
execute if score #c bw.v matches 10..19 run function bw:menu/open
execute if score #c bw.v matches 20..39 run function bw:menu/maps
