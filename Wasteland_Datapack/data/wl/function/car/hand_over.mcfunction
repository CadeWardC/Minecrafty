tag @s add wl.dugup
data merge entity @s {PickupDelay:0s,Motion:[0d,0d,0d]}
execute on origin run return 0
tp @s @a[tag=wl.driver,limit=1]
