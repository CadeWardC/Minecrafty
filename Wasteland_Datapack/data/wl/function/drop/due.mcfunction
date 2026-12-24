execute store result score #drop_t wl.v run random value 1500..2700
execute as @r[gamemode=!creative,gamemode=!spectator,tag=!wl.safe,predicate=wl:overworld] at @s run function wl:drop/call
