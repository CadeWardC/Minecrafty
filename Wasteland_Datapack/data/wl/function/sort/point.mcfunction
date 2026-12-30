summon minecraft:marker ~ ~ ~ {Tags:["wl.hit"]}
execute as @e[type=minecraft:marker,tag=wl.hit,distance=..0.1,limit=1] run function wl:sort/where
