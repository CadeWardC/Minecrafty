execute unless data entity @s {DeathTime:0s} run return 0
execute store result score #h wl.v run data get entity @s Health 100
$scoreboard players set #d wl.v $(n)
scoreboard players operation #d wl.v *= #100 wl.v
execute if score #h wl.v > #d wl.v run scoreboard players operation #h wl.v = #d wl.v
scoreboard players operation #gx wl.v += #h wl.v
# a blast knocks the shield out of the way
execute if entity @s[tag=wl.riot] run function wl:mob/shock
$execute if entity @a[tag=wl.shooter,limit=1] run return run damage @s $(n) wl:blast by @a[tag=wl.shooter,limit=1]
$damage @s $(n) wl:blast
