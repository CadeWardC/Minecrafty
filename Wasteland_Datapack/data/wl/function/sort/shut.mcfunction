execute if score #side wl.v matches 0 run data remove entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f[{s:0}]
execute if score #side wl.v matches 1 run data remove entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f[{s:1}]
execute if score #side wl.v matches 2 run data remove entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f[{s:2}]
execute if score #side wl.v matches 3 run data remove entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f[{s:3}]
execute if score #side wl.v matches 0 run scoreboard players set @s wl.s0 0
execute if score #side wl.v matches 1 run scoreboard players set @s wl.s1 0
execute if score #side wl.v matches 2 run scoreboard players set @s wl.s2 0
execute if score #side wl.v matches 3 run scoreboard players set @s wl.s3 0
execute if score #side wl.v matches 0 run data modify storage wl:sort msg set value {"text": "South: shut", "color": "yellow"}
execute if score #side wl.v matches 1 run data modify storage wl:sort msg set value {"text": "West: shut", "color": "yellow"}
execute if score #side wl.v matches 2 run data modify storage wl:sort msg set value {"text": "North: shut", "color": "yellow"}
execute if score #side wl.v matches 3 run data modify storage wl:sort msg set value {"text": "East: shut", "color": "yellow"}
