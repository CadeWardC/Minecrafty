execute if score #dkind wl.v matches 0 run tellraw @a[predicate=wl:overworld] {"text": "The air drop is gone.", "color": "gray"}
execute if score #dkind wl.v matches 1 run tellraw @a[predicate=wl:overworld] {"text": "Nothing is left of the crashed helicopter.", "color": "gray"}
execute if score #dkind wl.v matches 2 run tellraw @a[predicate=wl:overworld] {"text": "Nothing is left of the crashed cargo plane.", "color": "gray"}
execute if score #dkind wl.v matches 3 run tellraw @a[predicate=wl:overworld] {"text": "Nothing is left of the downed gunship.", "color": "gray"}
function wl:drop/clear
