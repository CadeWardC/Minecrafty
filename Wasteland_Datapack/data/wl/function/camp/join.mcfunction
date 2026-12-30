tag @s add wl.camper
execute if entity @s[tag=!wl.gunpost] unless block ~ ~-1 ~ minecraft:dirt unless block ~ ~-1 ~ minecraft:coarse_dirt unless block ~ ~-1 ~ minecraft:gravel unless block ~ ~-1 ~ minecraft:tuff unless block ~ ~-1 ~ minecraft:cobbled_deepslate unless block ~ ~-1 ~ minecraft:dark_oak_planks run function wl:camp/post
