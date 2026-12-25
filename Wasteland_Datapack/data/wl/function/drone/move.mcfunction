execute if score #h wl.v matches 1 if score #t wl.v matches 1 run rotate @s ~1 25
execute if score #h wl.v matches 1 if score #t wl.v matches -1 run rotate @s ~-1 25
execute if score #h wl.v matches 2 if score #t wl.v matches 1 run rotate @s ~2 25
execute if score #h wl.v matches 2 if score #t wl.v matches -1 run rotate @s ~-2 25
execute if score #h wl.v matches 3 if score #t wl.v matches 1 run rotate @s ~3 25
execute if score #h wl.v matches 3 if score #t wl.v matches -1 run rotate @s ~-3 25
execute if score #h wl.v matches 4 if score #t wl.v matches 1 run rotate @s ~4 25
execute if score #h wl.v matches 4 if score #t wl.v matches -1 run rotate @s ~-4 25
execute if score #h wl.v matches 5 if score #t wl.v matches 1 run rotate @s ~5 25
execute if score #h wl.v matches 5 if score #t wl.v matches -1 run rotate @s ~-5 25
execute if score #s wl.v matches -5 at @s rotated ~ 0 positioned ^ ^ ^-0.25 run function wl:drone/step
execute if score #s wl.v matches -4 at @s rotated ~ 0 positioned ^ ^ ^-0.2 run function wl:drone/step
execute if score #s wl.v matches -3 at @s rotated ~ 0 positioned ^ ^ ^-0.15 run function wl:drone/step
execute if score #s wl.v matches -2 at @s rotated ~ 0 positioned ^ ^ ^-0.1 run function wl:drone/step
execute if score #s wl.v matches -1 at @s rotated ~ 0 positioned ^ ^ ^-0.05 run function wl:drone/step
execute if score #s wl.v matches 1 at @s rotated ~ 0 positioned ^ ^ ^0.05 run function wl:drone/step
execute if score #s wl.v matches 2 at @s rotated ~ 0 positioned ^ ^ ^0.1 run function wl:drone/step
execute if score #s wl.v matches 3 at @s rotated ~ 0 positioned ^ ^ ^0.15 run function wl:drone/step
execute if score #s wl.v matches 4 at @s rotated ~ 0 positioned ^ ^ ^0.2 run function wl:drone/step
execute if score #s wl.v matches 5 at @s rotated ~ 0 positioned ^ ^ ^0.25 run function wl:drone/step
execute if score #s wl.v matches 6 at @s rotated ~ 0 positioned ^ ^ ^0.3 run function wl:drone/step
execute if score #s wl.v matches 7 at @s rotated ~ 0 positioned ^ ^ ^0.35 run function wl:drone/step
execute if score #s wl.v matches 8 at @s rotated ~ 0 positioned ^ ^ ^0.4 run function wl:drone/step
execute if score #s wl.v matches 9 at @s rotated ~ 0 positioned ^ ^ ^0.45 run function wl:drone/step
execute if score #up wl.v matches 1 if score #dn wl.v matches 0 at @s positioned ~ ~0.25 ~ run function wl:drone/step
execute if score #dn wl.v matches 1 if score #up wl.v matches 0 at @s positioned ~ ~-0.25 ~ run function wl:drone/step
