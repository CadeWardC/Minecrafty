execute store result score #r wl.v run random value 1..10
execute if score #r wl.v matches ..5 run function wl:spawn/walker
execute if score #r wl.v matches 6..8 run function wl:spawn/runner
execute if score #r wl.v matches 9 run function wl:spawn/spitter
execute if score #r wl.v matches 10 run function wl:spawn/bomber
execute as @e[type=minecraft:zombie,distance=..1.2,tag=!wl.boss,tag=!wl.brood] run function wl:boss/child
