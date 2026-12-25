execute store result score #from wl.v run data get entity @a[tag=wl.shooter,limit=1] Rotation[0]
function wl:mob/shield
execute if score #blocked wl.v matches 1 run function wl:mob/clang
