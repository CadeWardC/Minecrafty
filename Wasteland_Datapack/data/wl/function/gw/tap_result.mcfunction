function wl:gw/look
execute if score @s wl.made matches -1 run return run title @a[tag=wl.who] actionbar {"text": "Put gun parts into the frames, or tap the book", "color": "yellow"}
execute if score @s wl.made matches ..-2 run return run title @a[tag=wl.who] actionbar {"text": "Something is missing", "color": "yellow"}
execute if score @s wl.made matches 84 run function wl:gw/build_84
execute if score @s wl.made matches 85 run function wl:gw/build_85
execute if score @s wl.made matches 86 run function wl:gw/build_86
execute if score @s wl.made matches 87 run function wl:gw/build_87
execute if score @s wl.made matches 88 run function wl:gw/build_88
execute if score @s wl.made matches 89 run function wl:gw/build_89
execute if score @s wl.made matches 90 run function wl:gw/build_90
execute if score @s wl.made matches 91 run function wl:gw/build_91
scoreboard players set @s wl.made -99
function wl:gw/look
