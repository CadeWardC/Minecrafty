execute align xyz positioned ~.5 ~.5 ~.5 if entity @e[type=minecraft:marker,tag=wl.glow,distance=..0.4] run return run scoreboard players set @e[type=minecraft:marker,tag=wl.glow,distance=..0.4] wl.age 3
execute unless block ~ ~ ~ #minecraft:air run return 0
setblock ~ ~ ~ minecraft:light[level=13]
execute align xyz positioned ~.5 ~.5 ~.5 run summon minecraft:marker ~ ~ ~ {Tags:["wl.glow","wl.new"]}
execute align xyz positioned ~.5 ~.5 ~.5 run scoreboard players set @e[type=minecraft:marker,tag=wl.glow,distance=..0.4] wl.age 3
