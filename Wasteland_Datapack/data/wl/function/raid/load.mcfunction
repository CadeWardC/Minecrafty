scoreboard objectives add wl.calm dummy
scoreboard objectives add wl.drop trigger
scoreboard players add #raid wl.v 0
scoreboard players add #drop wl.v 0
scoreboard players add #dkind wl.v 0
scoreboard players add #hunter wl.v 0
scoreboard players set #-1 wl.v -1
scoreboard players set #8 wl.v 8
scoreboard players set #10 wl.v 10
execute unless score #drop_t wl.v matches 1.. store result score #drop_t wl.v run random value 1500..2700
execute unless score #hunt_t wl.v matches 1.. store result score #hunt_t wl.v run random value 1800..3600
