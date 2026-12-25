execute as @a[tag=wl.driver,limit=1] if items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{}}] run return 0
# what the keys do stays up for a moment
execute as @a[tag=wl.driver,limit=1] if score @s wl.hint matches 1.. run return run scoreboard players remove @s wl.hint 1
scoreboard players operation #a wl.v = @s wl.spd
execute if score #a wl.v matches ..-1 run scoreboard players operation #a wl.v *= #-1 wl.v
scoreboard players operation #a wl.v *= #72 wl.v
execute store result storage wl:car h.v int .001 run scoreboard players get #a wl.v
scoreboard players operation #a wl.v = #tank wl.v
scoreboard players operation #a wl.v /= #100 wl.v
scoreboard players operation #f wl.v = @s wl.fuel
scoreboard players operation #f wl.v /= #a wl.v
execute store result storage wl:car h.f int 1 run scoreboard players get #f wl.v
scoreboard players operation #h wl.v = @s wl.hp
execute if score #h wl.v matches ..-1 run scoreboard players set #h wl.v 0
scoreboard players operation #h wl.v *= #100 wl.v
scoreboard players operation #h wl.v /= #full wl.v
execute store result storage wl:car h.h int 1 run scoreboard players get #h wl.v
data modify storage wl:car h.fc set value "white"
execute if score #f wl.v matches ..15 run data modify storage wl:car h.fc set value "red"
data modify storage wl:car h.hc set value "white"
execute if score #h wl.v matches ..25 run data modify storage wl:car h.hc set value "red"
execute if score @s wl.hp matches ..0 run return run title @a[tag=wl.driver] actionbar {"text": "Broken down. Fix it with a Repair Kit, steel or scrap", "color": "red"}
execute if score @s wl.fuel matches ..0 if entity @s[tag=wl.ev] run return run title @a[tag=wl.driver] actionbar {"text": "The battery is empty. Park it at a Charging Station, or use a Car Battery on it", "color": "red"}
execute if score @s wl.fuel matches ..0 run return run title @a[tag=wl.driver] actionbar {"text": "Out of fuel. Get out and use a Fuel Can on it", "color": "red"}
execute as @a[tag=wl.driver,limit=1] run function wl:skill/tail
function wl:car/what_fuel
data modify storage wl:car h.n set value ""
data modify storage wl:car h.nc set value "aqua"
execute if entity @s[tag=wl.u_nitro] run data modify storage wl:car h.n set value "    Nitro"
execute unless score @s wl.nit matches 0 run data modify storage wl:car h.nc set value "dark_gray"
function wl:car/gun_text
execute if entity @s[tag=!wl.air] run return run function wl:car/hud_show with storage wl:car h
execute store result storage wl:car h.y int 1 run data get entity @s Pos[1]
data modify storage wl:car h.sc set value "yellow"
execute if entity @s[tag=wl.plane,tag=wl.up] if score @s wl.spd < #stall wl.v run data modify storage wl:car h.sc set value "red"
function wl:car/hud_air with storage wl:car h
