scoreboard players set @s wl.chase 0
scoreboard players set @s wl.pw 0
attribute @s minecraft:follow_range base set 28
scoreboard players set @s wl.quiet 0
execute if score #sly wl.v matches 1 at @s run function wl:mob/notice
