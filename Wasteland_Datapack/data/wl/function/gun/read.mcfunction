data modify storage wl:gun h set from entity @s SelectedItem.components."minecraft:custom_data".gun
function wl:gun/lookup with storage wl:gun h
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
execute store result score #sniper wl.v run data get storage wl:gun s.sniper
execute store result score #overlay wl.v run data get storage wl:gun s.overlay
