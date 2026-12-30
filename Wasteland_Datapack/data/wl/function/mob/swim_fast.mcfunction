# under water, or level with the surface
execute if block ^ ^ ^0.615 #wl:walk_through if block ^ ^1 ^0.615 #wl:walk_through positioned ^ ^ ^0.265 if predicate wl:wet run return run tp @s ~ ~ ~
execute rotated ~ 0 if block ^ ^ ^0.615 #wl:walk_through if block ^ ^1 ^0.615 #wl:walk_through run return run tp @s ^ ^ ^0.265
# out of the water over an edge
execute rotated ~ 0 if block ^ ^1 ^0.615 #wl:walk_through if block ^ ^2 ^0.615 #wl:walk_through if block ~ ~2 ~ #wl:walk_through run return run tp @s ^ ^1.02 ^0.465
# or up along a wall
execute if block ~ ~2 ~ #wl:walk_through positioned ~ ~0.265 ~ if predicate wl:wet run tp @s ~ ~ ~
