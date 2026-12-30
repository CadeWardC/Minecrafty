scoreboard players operation #aim wl.v = @s wl.face
scoreboard players add #aim wl.v 1
scoreboard players set #left wl.v 32
execute rotated as @s positioned ^ ^ ^1 run function wl:belt/next
