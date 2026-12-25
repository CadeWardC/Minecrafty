summon minecraft:phantom ~ ~ ~
execute as @e[type=minecraft:phantom,tag=!wl.bird,distance=..1,limit=1,sort=nearest] at @s run function wl:beast/make_bird
