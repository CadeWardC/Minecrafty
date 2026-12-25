scoreboard players operation @s wl.cd = #delay wl.v
scoreboard players remove #ammo wl.v 1
function wl:gun/write
playsound wl:rocket player @a ~ ~ ~ 3
function wl:bomb/go_missile
execute anchored eyes positioned ^ ^-.1 ^-1.2 run particle minecraft:campfire_cosy_smoke ~ ~ ~ .15 .15 .15 .02 6
data modify storage wl:gun r set value {y:0.0d,p:-4.0d}
function wl:gun/recoil with storage wl:gun r
function wl:gun/hud
