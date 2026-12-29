scoreboard players operation @s wl.cd = #delay wl.v
scoreboard players remove #ammo wl.v 1
function wl:gun/write
$playsound wl:$(sound) player @a ~ ~ ~ 3
# aimed shots use the aimed numbers. A sniper scope needs a moment to settle
scoreboard players set #aimed wl.v 0
execute if score #sniper wl.v matches 0 if score @s wl.aim matches 1 if score @s wl.steady >= #slow wl.v run scoreboard players set #aimed wl.v 1
execute if score #sniper wl.v matches 1 if score @s wl.aimt matches 6.. run scoreboard players set #aimed wl.v 1
execute if score #aimed wl.v matches 1 run scoreboard players operation #hip wl.v = #aim wl.v
execute if score #aimed wl.v matches 1 run scoreboard players operation #rng wl.v = #rng_aim wl.v
execute if score #aimed wl.v matches 1 run scoreboard players operation #rec wl.v = #rec_aim wl.v
function wl:skill/aim
scoreboard players set #gx wl.v 0
scoreboard players set #sly_paid wl.v 0
# the ray moves in half blocks up to twice the range; damage is halved past the first half
scoreboard players operation #far wl.v = #rng wl.v
scoreboard players operation #far wl.v *= #2 wl.v
scoreboard players operation #steps wl.v = #rng wl.v
scoreboard players operation #steps wl.v *= #4 wl.v
scoreboard players set #hitmark wl.v 0
tag @s add wl.shooter
execute anchored eyes positioned ^-.3 ^-.25 ^1.1 run particle minecraft:smoke ~ ~ ~ .03 .03 .03 .01 3
execute anchored eyes positioned ^ ^ ^ run function wl:gun/pellet
tag @s remove wl.shooter
execute if score #hitmark wl.v matches 1 run playsound wl:hit player @s ~ ~ ~ .5 1
execute if score #hitmark wl.v matches 2 run playsound wl:hit player @s ~ ~ ~ .7 1.25
execute if score #gx wl.v matches 1.. run function wl:skill/shot
# recoil
execute store result score #ry wl.v run random value -40..40
scoreboard players operation #ry wl.v *= #rec wl.v
execute store result storage wl:gun r.y double 0.0001 run scoreboard players get #ry wl.v
execute store result storage wl:gun r.p double -0.01 run scoreboard players get #rec wl.v
function wl:gun/recoil with storage wl:gun r
execute unless score @s wl.loud matches 1.. run function wl:gun/noise
function wl:gun/hud
