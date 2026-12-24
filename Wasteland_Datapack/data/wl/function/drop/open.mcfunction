summon minecraft:item_display ~ ~30 ~ {Tags:["wl.crate"],teleport_duration:2,view_range:3f,item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:airdrop"}},item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,1f,0f],scale:[2f,2f,2f]}}
execute store result score #n wl.v if entity @a[gamemode=!creative,gamemode=!spectator,tag=!wl.safe,distance=..64]
execute positioned ~5 ~ ~2 positioned over motion_blocking_no_leaves run function wl:spawn/raider
execute positioned ~-5 ~ ~-2 positioned over motion_blocking_no_leaves run function wl:spawn/raider
execute positioned ~2 ~ ~-5 positioned over motion_blocking_no_leaves run function wl:spawn/raider
execute positioned ~-2 ~ ~5 positioned over motion_blocking_no_leaves run function wl:spawn/raider
execute if score #n wl.v matches 2.. positioned ~7 ~ ~-4 positioned over motion_blocking_no_leaves run function wl:spawn/raider
execute if score #n wl.v matches 2.. positioned ~-7 ~ ~4 positioned over motion_blocking_no_leaves run function wl:spawn/raider
execute if score #n wl.v matches 3.. positioned ~4 ~ ~7 positioned over motion_blocking_no_leaves run function wl:spawn/raider
execute if score #n wl.v matches 3.. positioned ~-4 ~ ~-7 positioned over motion_blocking_no_leaves run function wl:spawn/raider
