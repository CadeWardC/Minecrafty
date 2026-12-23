scoreboard players operation #id wl.v = @s wl.id
execute on target run tag @s add wl.who
function wl:car/mine
data remove entity @s interaction
execute unless entity @a[tag=wl.who,tag=wl.ride] as @e[type=minecraft:pig,tag=wl.car,tag=wl.me,distance=..6,limit=1] at @s run function wl:car/use
tag @a[tag=wl.who] remove wl.who
tag @e[tag=wl.me,distance=..12] remove wl.me
