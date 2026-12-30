execute if entity @s[tag=wl.gwbusy] run return run title @a[tag=wl.who] actionbar {"text": "Something is being built here", "color": "yellow"}
function wl:gw/look
execute if entity @a[tag=wl.who,limit=1,predicate=wl:sneaking] run return run function wl:gw/tap_book
execute if score @s wl.made matches 0.. run return run function wl:gw/start
function wl:gw/tap_book
