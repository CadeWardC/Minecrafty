execute unless predicate wl:wet run return run tag @s remove wl.wet
scoreboard players set #deep wl.v 0
execute positioned ~ ~1.2 ~ if predicate wl:wet run scoreboard players set #deep wl.v 1
execute positioned ~ ~-.7 ~ if predicate wl:wet run scoreboard players set #deep wl.v 1
scoreboard players set #to wl.v 0
execute on target if entity @s[type=minecraft:player,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run function wl:mob/wade
execute if score #to wl.v matches 0 run return 0
execute unless entity @a[tag=wl.wade,distance=1.3..] run return run tag @a[tag=wl.wade] remove wl.wade
execute facing entity @a[tag=wl.wade,limit=1] feet run function wl:mob/swim
tag @a[tag=wl.wade] remove wl.wade
