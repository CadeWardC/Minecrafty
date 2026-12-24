tag @a remove wl.hprey
tag @e[type=minecraft:player,gamemode=!creative,gamemode=!spectator,tag=!wl.safe,distance=..70,limit=1,sort=nearest] add wl.hprey
execute unless entity @e[type=minecraft:player,tag=wl.hprey,limit=1] run function wl:hunter/leave
