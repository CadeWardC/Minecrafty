clear @s[gamemode=!creative] *[minecraft:custom_data~{wl:"soul"}] 10
summon minecraft:marker ~ ~1 ~ {Tags:["wl.rite","wl.r_jugger"]}
tellraw @a[distance=..100] [{"text": "The Juggernaut is coming.", "color": "dark_red", "bold": true}]
playsound minecraft:block.end_portal.spawn hostile @a ~ ~ ~ 3 .6
schedule function wl:boss/rite 1t replace
