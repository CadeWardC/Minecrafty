execute if block ~ ~ ~ tnt align xyz positioned ~0.5 ~ ~0.5 run return run function bw:use/tnt_light
scoreboard players remove #ray bw.v 1
execute if score #ray bw.v matches 1.. positioned ^ ^ ^0.1 run function bw:use/tnt_ray
