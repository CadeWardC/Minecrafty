execute on attacker run tag @s add wl.who
data remove entity @s attack
execute unless entity @a[tag=wl.who,predicate=wl:sneaking] run title @a[tag=wl.who] actionbar {"text": "Sneak and punch to pick it up", "color": "yellow"}
execute if entity @a[tag=wl.who,predicate=wl:sneaking] run function wl:gw/pick
tag @a[tag=wl.who] remove wl.who
