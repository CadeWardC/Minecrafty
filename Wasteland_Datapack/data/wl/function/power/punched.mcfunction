execute on attacker run tag @s add wl.who
data remove entity @s attack
execute unless entity @s[tag=wl.lent] if entity @a[tag=wl.who,predicate=wl:sneaking] run execute positioned ~ ~.51 ~ as @e[type=minecraft:item_display,tag=wl.dev,distance=..0.45,limit=1,sort=nearest] at @s run function wl:power/pick
execute unless entity @s[tag=wl.lent] unless entity @a[tag=wl.who,predicate=wl:sneaking] run title @a[tag=wl.who] actionbar {"text": "Sneak and punch to pick it up", "color": "yellow"}
tag @a[tag=wl.who] remove wl.who
