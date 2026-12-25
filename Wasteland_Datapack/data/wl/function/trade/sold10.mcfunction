scoreboard players set #n wl.v 0
execute store result score #n wl.v run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"rifle",gun:{scope:"none",mz:"none",rail:"none",mg:"none",tr:"none",ch:"none",ammo:0}}] 1
execute if score #n wl.v matches 0 store result score #n wl.v run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"rifle",gun:{scope:"none",mz:"none",rail:"none",mg:"none",tr:"none",ch:"none"}}] 1
execute if score #n wl.v matches 0 run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"rifle"}] 1
give @s minecraft:music_disc_relic[minecraft:item_name={"text": "Scrap Metal"},minecraft:item_model="wl:scrap",minecraft:lore=[{"text": "Rusty, but it melts", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "scrap"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable] 40
data modify storage wl:ui t.msg set value "Sold Assault Rifle for 40 Scrap Metal"
data modify storage wl:ui t.col set value "green"
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
