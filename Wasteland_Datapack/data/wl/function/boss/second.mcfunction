function wl:boss/show
execute if entity @s[tag=wl.t_burning] run particle minecraft:flame ~ ~1.4 ~ .6 .9 .6 .03 20
execute if entity @s[tag=wl.t_burning] as @a[distance=..3.2,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run damage @s 2 minecraft:on_fire
execute if entity @s[tag=wl.t_poison] run particle minecraft:item_slime ~ ~1.4 ~ .6 .9 .6 .03 8
execute if entity @s[tag=wl.t_poison] as @a[distance=..3.2,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run effect give @s minecraft:poison 3 0
execute if entity @s[tag=wl.t_healing] run function wl:boss/mend
execute if entity @s[tag=wl.t_leader] run scoreboard players add @s wl.pack 1
execute if entity @s[tag=wl.t_leader] if score @s wl.pack matches 30.. run function wl:boss/pack
