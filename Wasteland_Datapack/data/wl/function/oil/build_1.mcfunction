execute unless block ~0 ~0 ~0 #minecraft:replaceable run return 0
execute unless block ~0 ~0 ~-1 #minecraft:replaceable run return 0
execute unless block ~0 ~0 ~-3 #minecraft:replaceable run return 0
execute unless block ~0 ~1 ~-3 #minecraft:replaceable run return 0
execute unless block ~0 ~2 ~-3 #minecraft:replaceable run return 0
execute unless block ~0 ~0 ~-6 #minecraft:replaceable run return 0
setblock ~0 ~0 ~-1 minecraft:polished_blackstone
setblock ~0 ~0 ~-6 minecraft:polished_blackstone
setblock ~0 ~0 ~-3 minecraft:iron_bars
setblock ~0 ~1 ~-3 minecraft:iron_bars
setblock ~0 ~2 ~-3 minecraft:iron_bars
summon minecraft:marker ~ ~-.5 ~ {Tags:["wl.put","wl.k_oil_pump"]}
