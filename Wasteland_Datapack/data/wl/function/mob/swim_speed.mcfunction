# under water, or level with the surface
execute if block ^ ^ ^0.600 #wl:walk_through if block ^ ^1 ^0.600 #wl:walk_through positioned ^ ^ ^0.25 if predicate wl:wet run return run tp @s ~ ~ ~
execute rotated ~ 0 if block ^ ^ ^0.600 #wl:walk_through if block ^ ^1 ^0.600 #wl:walk_through run return run tp @s ^ ^ ^0.25
# out of the water over an edge
execute rotated ~ 0 if block ^ ^1 ^0.600 #wl:walk_through if block ^ ^2 ^0.600 #wl:walk_through if block ~ ~2 ~ #wl:walk_through run return run tp @s ^ ^1.02 ^0.450
# or up along a wall
execute if block ~ ~2 ~ #wl:walk_through positioned ~ ~0.25 ~ if predicate wl:wet run tp @s ~ ~ ~
