execute unless block ~0 ~0 ~0 #minecraft:replaceable run return 0
execute unless block ~-1 ~0 ~0 #minecraft:replaceable run return 0
execute unless block ~-3 ~0 ~0 #minecraft:replaceable run return 0
execute unless block ~-3 ~1 ~0 #minecraft:replaceable run return 0
execute unless block ~-3 ~2 ~0 #minecraft:replaceable run return 0
execute unless block ~-6 ~0 ~0 #minecraft:replaceable run return 0
setblock ~-1 ~0 ~0 minecraft:polished_blackstone
setblock ~-6 ~0 ~0 minecraft:polished_blackstone
setblock ~-3 ~0 ~0 minecraft:iron_bars
setblock ~-3 ~1 ~0 minecraft:iron_bars
setblock ~-3 ~2 ~0 minecraft:iron_bars
summon minecraft:marker ~ ~-.5 ~ {Tags:["wl.put","wl.k_oil_pump"]}
