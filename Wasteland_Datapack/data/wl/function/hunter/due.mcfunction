execute store result score #hunt_t wl.v run random value 1800..3600
execute as @r[gamemode=!creative,gamemode=!spectator,tag=!wl.safe,predicate=wl:overworld,scores={wl.lived=24000..}] at @s run function wl:hunter/call
