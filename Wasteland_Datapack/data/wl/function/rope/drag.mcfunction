execute if predicate wl:wet positioned ~ ~1.2 ~ if predicate wl:wet positioned ~ ~-1.2 ~ if block ^ ^ ^0.54 #wl:walk_through positioned ~ ~1 ~ if block ^ ^ ^0.54 #wl:walk_through positioned ~ ~-1 ~ run return run tp @s ^ ^ ^0.24
execute rotated ~ 0 if block ^ ^ ^0.54 #wl:walk_through if block ^ ^1 ^0.54 #wl:walk_through run return run tp @s ^ ^ ^0.24
# up a step, never through a wall
execute rotated ~ 0 if block ^ ^1 ^0.54 #wl:walk_through if block ^ ^2 ^0.54 #wl:walk_through if block ~ ~2 ~ #wl:walk_through run tp @s ^ ^1.02 ^0.24
