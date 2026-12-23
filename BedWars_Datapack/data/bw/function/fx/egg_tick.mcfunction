scoreboard players add @s bw.fuse 1
execute if score @s bw.fuse matches 32.. run return run kill @s
execute if score @s bw.fuse matches ..2 run return 0
scoreboard players set #et2 bw.v 0
execute on origin run scoreboard players operation #et2 bw.v = @s bw.team
execute if score #et2 bw.v matches 1 run fill ~ ~-2 ~ ~1 ~-2 ~1 red_wool replace air
execute if score #et2 bw.v matches 2 run fill ~ ~-2 ~ ~1 ~-2 ~1 blue_wool replace air
execute if score #et2 bw.v matches 3 run fill ~ ~-2 ~ ~1 ~-2 ~1 lime_wool replace air
execute if score #et2 bw.v matches 4 run fill ~ ~-2 ~ ~1 ~-2 ~1 yellow_wool replace air
execute if score #et2 bw.v matches 5 run fill ~ ~-2 ~ ~1 ~-2 ~1 light_blue_wool replace air
execute if score #et2 bw.v matches 6 run fill ~ ~-2 ~ ~1 ~-2 ~1 white_wool replace air
execute if score #et2 bw.v matches 7 run fill ~ ~-2 ~ ~1 ~-2 ~1 pink_wool replace air
execute if score #et2 bw.v matches 8 run fill ~ ~-2 ~ ~1 ~-2 ~1 gray_wool replace air
execute if score #et2 bw.v matches 9 run fill ~ ~-2 ~ ~1 ~-2 ~1 orange_wool replace air
execute if score #et2 bw.v matches 10 run fill ~ ~-2 ~ ~1 ~-2 ~1 purple_wool replace air
execute if score #et2 bw.v matches 11 run fill ~ ~-2 ~ ~1 ~-2 ~1 green_wool replace air
execute if score #et2 bw.v matches 12 run fill ~ ~-2 ~ ~1 ~-2 ~1 cyan_wool replace air
execute if score #et2 bw.v matches 13 run fill ~ ~-2 ~ ~1 ~-2 ~1 brown_wool replace air
execute if score #et2 bw.v matches 14 run fill ~ ~-2 ~ ~1 ~-2 ~1 light_gray_wool replace air
execute if score #et2 bw.v matches 15 run fill ~ ~-2 ~ ~1 ~-2 ~1 magenta_wool replace air
execute if score #et2 bw.v matches 16 run fill ~ ~-2 ~ ~1 ~-2 ~1 black_wool replace air
playsound block.wool.place block @a ~ ~ ~ 0.6 1.4
