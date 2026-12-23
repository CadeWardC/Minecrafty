scoreboard players remove #end bw.v 1
execute at @a[tag=bw.winner] run summon firework_rocket ~ ~1 ~ {LifeTime:20,FireworksItem:{id:"minecraft:firework_rocket",count:1,components:{"minecraft:fireworks":{flight_duration:1b,explosions:[{shape:"large_ball",colors:[I;16766720,65280,16711680]}]}}}}
execute if score #end bw.v matches ..0 run function bw:reset
