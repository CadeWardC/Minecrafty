scoreboard players set #ok wl.v 0
execute if score #driver wl.v matches 1 if score @s wl.hp matches 1.. if score @s wl.fuel matches 1.. run scoreboard players set #ok wl.v 1
scoreboard players set #gnd wl.v 0
execute if entity @s[nbt={OnGround:1b}] run scoreboard players set #gnd wl.v 1
execute if entity @s[tag=wl.went] run function wl:car/ahead
execute if score @s wl.spd matches 1.. run function wl:car/nose
execute if score #gnd wl.v matches 1 if entity @s[tag=wl.up] run function wl:car/touch
execute if score #gnd wl.v matches 0 run tag @s add wl.up
scoreboard players set #by wl.v 0
execute if entity @s[tag=wl.heli] run function wl:car/heli
execute if entity @s[tag=wl.plane] run function wl:car/plane
execute store result score #y wl.v run data get entity @s Pos[1]
execute if score #y wl.v matches 300.. if score @s wl.vy matches 1.. run scoreboard players set @s wl.vy 0
# lean into turns
scoreboard players operation #by wl.v *= #bank wl.v
scoreboard players operation #by wl.v /= #100 wl.v
execute if score #gnd wl.v matches 1 run scoreboard players set #by wl.v 0
scoreboard players operation #d wl.v = #by wl.v
scoreboard players operation #d wl.v -= @s wl.rol
execute if score #d wl.v matches 40.. run scoreboard players set #d wl.v 40
execute if score #d wl.v matches ..-40 run scoreboard players set #d wl.v -40
scoreboard players operation @s wl.rol += #d wl.v
execute unless score #d wl.v matches 0 store result storage wl:car y.rol float .0017453 run scoreboard players get @s wl.rol
execute unless score #d wl.v matches 0 run function wl:car/lean with storage wl:car y
execute if score #ok wl.v matches 1 if entity @s[tag=!wl.on] run function wl:car/spin_on
execute if score #ok wl.v matches 0 if entity @s[tag=wl.on] run function wl:car/spin_off
function wl:car/push_air
