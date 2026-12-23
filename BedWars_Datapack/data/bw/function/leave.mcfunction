# Takes everybody out of Bed Wars. A running match is stopped and wiped first.
execute if score #state bw.v matches 1..4 run function bw:reset
tag @a remove bw.join
# Handled next tick by menu/handle, so everyone lands at the world spawn and not where this was run
scoreboard players set @a[tag=bw.in] bw.menu 5
