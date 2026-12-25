scoreboard players operation #net wl.v = @s wl.gn
scoreboard players operation #cur wl.v = @s wl.cam
execute if score @s wl.cam matches -1 run return run function wl:cam/next
# one press, one camera
execute if score #t wl.v matches 0 run scoreboard players set @s wl.gh 0
execute unless score #t wl.v matches 0 run scoreboard players add @s wl.gh 1
execute if score @s wl.gh matches 1 if score #t wl.v matches 1 run return run function wl:cam/next
execute if score @s wl.gh matches 1 if score #t wl.v matches -1 run return run function wl:cam/last
# still there and still on?
scoreboard players set #ok wl.v 0
execute if score #r wl.v matches 5 at @e[type=minecraft:mannequin,tag=wl.my,limit=1] as @e[type=minecraft:item_display,tag=wl.d_camera,tag=wl.on,distance=..66] if score @s wl.id = #cur wl.v if score @s wl.net = #net wl.v run scoreboard players set #ok wl.v 1
execute if score #r wl.v matches 5 if score #ok wl.v matches 0 run return run function wl:cam/next
# it swings from side to side
scoreboard players add @s wl.gs 1
execute if score @s wl.gs matches 320.. run scoreboard players set @s wl.gs 0
execute if score @s wl.gs matches 80..239 as @e[type=minecraft:item_display,tag=wl.my,limit=1] at @s run rotate @s ~-0.5 ~
execute unless score @s wl.gs matches 80..239 as @e[type=minecraft:item_display,tag=wl.my,limit=1] at @s run rotate @s ~0.5 ~
execute if score #r wl.v matches 3 run function wl:cam/hud
execute if score #r wl.v matches 13 run function wl:cam/hud
