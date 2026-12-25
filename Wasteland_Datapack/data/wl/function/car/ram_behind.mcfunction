$execute rotated $(yaw) 0 positioned ^ ^.3 ^-1.3 unless entity @e[type=#wl:hostile,tag=!wl.pet,distance=..2] run return 0
scoreboard players operation #a wl.v = @s wl.spd
execute if score #a wl.v matches ..-1 run scoreboard players operation #a wl.v *= #-1 wl.v
scoreboard players operation #a wl.v *= #ram wl.v
execute store result storage wl:car r.n int .001 run scoreboard players get #a wl.v
data modify storage wl:car r.v set from storage wl:car m
data modify storage wl:car r.v[1] set value .45d
scoreboard players set #cost wl.v 0
scoreboard players set #slow wl.v 100
$execute rotated $(yaw) 0 positioned ^ ^.3 ^-1.3 as @e[type=#wl:hostile,tag=!wl.pet,distance=..2] at @s run function wl:car/hit with storage wl:car r
execute if score #cost wl.v matches 1.. as @a[tag=wl.driver,limit=1] run function wl:skill/ram
execute if entity @s[tag=wl.u_spiked_ram] run function wl:car/spare
scoreboard players operation @s wl.hp -= #cost wl.v
scoreboard players operation @s wl.spd *= #slow wl.v
scoreboard players operation @s wl.spd /= #100 wl.v
