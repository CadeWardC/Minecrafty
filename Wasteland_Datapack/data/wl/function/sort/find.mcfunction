scoreboard players set #was wl.v -1
$execute if data entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f[{k:"$(k)"}] store result score #was wl.v run data get entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f[{k:"$(k)"}].s
