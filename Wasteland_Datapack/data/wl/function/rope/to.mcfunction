execute store result score #sx wl.v run data get entity @s Pos[0] 1000
scoreboard players operation #sx wl.v -= #rx wl.v
execute store result score #sy wl.v run data get entity @s Pos[1] 1000
scoreboard players operation #sy wl.v -= #ry wl.v
execute store result score #sz wl.v run data get entity @s Pos[2] 1000
scoreboard players operation #sz wl.v -= #rz wl.v
scoreboard players remove #sy wl.v 300
execute store result storage wl:mob l.x double .001 run scoreboard players get #sx wl.v
execute store result storage wl:mob l.xm double .0005 run scoreboard players get #sx wl.v
execute store result storage wl:mob l.y double .001 run scoreboard players get #sy wl.v
execute store result storage wl:mob l.ym double .0005 run scoreboard players get #sy wl.v
execute store result storage wl:mob l.z double .001 run scoreboard players get #sz wl.v
execute store result storage wl:mob l.zm double .0005 run scoreboard players get #sz wl.v
scoreboard players operation #o wl.v = #sx wl.v
scoreboard players operation #o wl.v *= #o wl.v
scoreboard players operation #p wl.v = #sz wl.v
scoreboard players operation #p wl.v *= #p wl.v
execute if score #o wl.v <= #p wl.v if score #sz wl.v matches 0.. run data modify storage wl:mob l merge value {a:1,b:0}
execute if score #o wl.v <= #p wl.v if score #sz wl.v matches ..-1 run data modify storage wl:mob l merge value {a:-1,b:0}
execute if score #o wl.v > #p wl.v if score #sx wl.v matches ..-1 run data modify storage wl:mob l merge value {a:0,b:1}
execute if score #o wl.v > #p wl.v if score #sx wl.v matches 0.. run data modify storage wl:mob l merge value {a:0,b:-1}
