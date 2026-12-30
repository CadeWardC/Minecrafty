execute store result score #r wl.v run random value 0..5
$execute if score #r wl.v matches 0 if entity @s[tag=!wl.t_burning] run return run function wl:boss/trait_burning {n:$(n)}
$execute if score #r wl.v matches 1 if entity @s[tag=!wl.t_healing] run return run function wl:boss/trait_healing {n:$(n)}
$execute if score #r wl.v matches 2 if entity @s[tag=!wl.t_armored] run return run function wl:boss/trait_armored {n:$(n)}
$execute if score #r wl.v matches 3 if entity @s[tag=!wl.t_fast] run return run function wl:boss/trait_fast {n:$(n)}
$execute if score #r wl.v matches 4 if entity @s[tag=!wl.t_poison] run return run function wl:boss/trait_poison {n:$(n)}
$execute if score #r wl.v matches 5 if entity @s[tag=!wl.t_leader] run return run function wl:boss/trait_leader {n:$(n)}
$function wl:boss/trait {n:$(n)}
