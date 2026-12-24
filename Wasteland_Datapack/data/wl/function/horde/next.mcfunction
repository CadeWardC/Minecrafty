scoreboard players remove #packs wl.v 1
execute as @r[gamemode=!creative,gamemode=!spectator,tag=!wl.safe,predicate=wl:overworld,tag=!wl.horded] at @s run function wl:horde/pick
execute if score #packs wl.v matches 1.. if entity @a[gamemode=!creative,gamemode=!spectator,tag=!wl.safe,predicate=wl:overworld,tag=!wl.horded] run function wl:horde/next
