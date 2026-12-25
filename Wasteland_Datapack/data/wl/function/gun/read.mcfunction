data modify storage wl:gun h set from entity @s SelectedItem.components."minecraft:custom_data".gun
# guns from before 0.7 know nothing about accessories
execute unless data storage wl:gun h.rail run data merge storage wl:gun {h:{sil:0,rail:"none",big:0,kind:"none"}}
function wl:gun/lookup with storage wl:gun h
data modify storage wl:gun s.tag set value ""
execute store result score #ammo wl.v run data get storage wl:gun h.ammo
execute store result score #mag wl.v run data get storage wl:gun s.mag
execute store result score #dmg wl.v run data get storage wl:gun s.dmg
execute store result score #delay wl.v run data get storage wl:gun s.delay
execute store result score #auto wl.v run data get storage wl:gun s.auto
execute store result score #reload wl.v run data get storage wl:gun s.reload
execute store result score #shells wl.v run data get storage wl:gun s.shells
execute store result score #pellets wl.v run data get storage wl:gun s.pellets
execute store result score #pierce wl.v run data get storage wl:gun s.pierce
execute store result score #hip wl.v run data get storage wl:gun s.hip
execute store result score #aim wl.v run data get storage wl:gun s.aim
execute store result score #rng wl.v run data get storage wl:gun s.rng
execute store result score #rng_aim wl.v run data get storage wl:gun s.rng_aim
execute store result score #rec wl.v run data get storage wl:gun s.rec
execute store result score #rec_aim wl.v run data get storage wl:gun s.rec_aim
execute store result score #noise wl.v run data get storage wl:gun s.noise
execute store result score #sniper wl.v run data get storage wl:gun s.sniper
execute store result score #overlay wl.v run data get storage wl:gun s.overlay
execute if data storage wl:gun h{sil:1} run function wl:gun/silenced
execute if data storage wl:gun h{rail:"laser"} run scoreboard players operation #hip wl.v /= #2 wl.v
execute if data storage wl:gun h{big:1} run function wl:gun/big_mag
scoreboard players set #kind wl.v 0
execute if data storage wl:gun h{kind:"fire"} run function wl:gun/kind_fire
execute if data storage wl:gun h{kind:"shock"} run function wl:gun/kind_shock
execute if data storage wl:gun h{kind:"ap"} run function wl:gun/kind_ap
