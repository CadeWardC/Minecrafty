execute if entity @s[tag=wl.done] run return 0
tag @s add wl.done
loot spawn ~ ~1 ~ loot wl:cache/boss
scoreboard players operation #n wl.v = @s wl.wave
scoreboard players set #k wl.v 3
scoreboard players operation #n wl.v /= #k wl.v
execute if score #n wl.v matches 6.. run scoreboard players set #n wl.v 5
scoreboard players operation #q wl.v = @s wl.fl
scoreboard players set #k wl.v 5
scoreboard players operation #q wl.v /= #k wl.v
scoreboard players operation #n wl.v += #q wl.v
execute if score #n wl.v matches 1.. run function wl:boss/more
execute store result score #r wl.v run random value 1..100
execute if entity @s[tag=wl.b_butcher] if score #r wl.v matches ..20 run loot spawn ~ ~1 ~ loot wl:cache/boss_gun
execute store result score #r wl.v run random value 1..100
execute if entity @s[tag=wl.b_butcher] if score #r wl.v matches ..35 run loot spawn ~ ~1 ~ loot wl:cache/heart
execute store result score #r wl.v run random value 1..100
execute if entity @s[tag=wl.b_brood] if score #r wl.v matches ..35 run loot spawn ~ ~1 ~ loot wl:cache/boss_gun
execute store result score #r wl.v run random value 1..100
execute if entity @s[tag=wl.b_brood] if score #r wl.v matches ..50 run loot spawn ~ ~1 ~ loot wl:cache/heart
execute store result score #r wl.v run random value 1..100
execute if entity @s[tag=wl.b_jugger] if score #r wl.v matches ..50 run loot spawn ~ ~1 ~ loot wl:cache/boss_gun
execute store result score #r wl.v run random value 1..100
execute if entity @s[tag=wl.b_jugger] if score #r wl.v matches ..70 run loot spawn ~ ~1 ~ loot wl:cache/heart
execute store result score #r wl.v run random value 1..100
execute if entity @s[tag=wl.b_storm] if score #r wl.v matches ..70 run loot spawn ~ ~1 ~ loot wl:cache/boss_gun
execute store result score #r wl.v run random value 1..100
execute if entity @s[tag=wl.b_storm] if score #r wl.v matches ..85 run loot spawn ~ ~1 ~ loot wl:cache/heart
execute store result score #r wl.v run random value 1..100
execute if entity @s[tag=wl.b_overlord] if score #r wl.v matches ..100 run loot spawn ~ ~1 ~ loot wl:cache/boss_gun
execute store result score #r wl.v run random value 1..100
execute if entity @s[tag=wl.b_overlord] if score #r wl.v matches ..100 run loot spawn ~ ~1 ~ loot wl:cache/heart
scoreboard players operation #xp wl.v = @s wl.fl
scoreboard players set #k wl.v 133
scoreboard players operation #xp wl.v *= #k wl.v
execute as @a[distance=..64,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] at @s run function wl:skill/gain_gunplay
execute as @a[distance=..64,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run experience add @s 200 points
playsound minecraft:entity.ender_dragon.death hostile @a ~ ~ ~ 3 1.4
playsound minecraft:ui.toast.challenge_complete master @a[distance=..64] ~ ~ ~ 60 .8
particle minecraft:soul ~ ~1.4 ~ 1 1.4 1 .12 160
particle minecraft:explosion_emitter ~ ~1 ~
execute if entity @s[tag=wl.b_butcher] run tellraw @a[distance=..200] [{"text": "The Butcher is dead.", "color": "gold"}]
execute if entity @s[tag=wl.b_brood] run tellraw @a[distance=..200] [{"text": "The Broodmother is dead.", "color": "gold"}]
execute if entity @s[tag=wl.b_jugger] run tellraw @a[distance=..200] [{"text": "The Juggernaut is dead.", "color": "gold"}]
execute if entity @s[tag=wl.b_storm] run tellraw @a[distance=..200] [{"text": "The Stormcaller is dead.", "color": "gold"}]
execute if entity @s[tag=wl.b_overlord] run tellraw @a[distance=..200] [{"text": "The Overlord is dead.", "color": "gold"}]
kill @s
