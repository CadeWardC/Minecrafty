function wl:gun/lookup with storage wl:gun h
data modify storage wl:gun s.tag set value ""
scoreboard players set #slow wl.v 0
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
execute store result score #own wl.v run data get storage wl:gun s.own
execute if data storage wl:gun h{mz:"silencer"} run function wl:gun/part_silencer
execute if data storage wl:gun h{mz:"choke"} run function wl:gun/part_choke
execute if data storage wl:gun h{mz:"long_barrel"} run function wl:gun/part_long_barrel
execute if data storage wl:gun h{mg:"ext_mag"} run function wl:gun/part_ext_mag
execute if data storage wl:gun h{mg:"quick_mag"} run function wl:gun/part_quick_mag
execute if data storage wl:gun h{mg:"shell_holder"} run function wl:gun/part_shell_holder
execute if data storage wl:gun h{rail:"laser"} run function wl:gun/part_laser
execute if data storage wl:gun h{rail:"foregrip"} run function wl:gun/part_foregrip
execute if data storage wl:gun h{rail:"bipod"} run function wl:gun/part_bipod
execute if data storage wl:gun h{tr:"rapid_trigger"} run function wl:gun/part_rapid_trigger
scoreboard players set #kind wl.v 0
execute if data storage wl:gun h{kind:"fire"} run function wl:gun/kind_fire
execute if data storage wl:gun h{kind:"shock"} run function wl:gun/kind_shock
execute if data storage wl:gun h{kind:"ap"} run function wl:gun/kind_ap
# a flamethrower burns like Fire Rounds, a railgun goes through shields like Piercing Rounds
execute if score #own wl.v matches 3 run scoreboard players set #kind wl.v 1
execute if score #own wl.v matches 4 run scoreboard players set #kind wl.v 3
