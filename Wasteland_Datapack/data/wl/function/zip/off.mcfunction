execute on passengers run tag @s add wl.zoff
execute on passengers run effect give @s minecraft:slow_falling 2 0 true
ride @a[tag=wl.zoff,limit=1] dismount
tp @a[tag=wl.zoff,limit=1] ~ ~ ~
tag @a[tag=wl.zoff] remove wl.zoff
playsound minecraft:block.chain.break player @a ~ ~ ~ 1 1.2
kill @s
