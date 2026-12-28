function wl:gun/mode_get
scoreboard players set #far wl.v 0
execute if items entity @s weapon.offhand * run scoreboard players set #far wl.v 1
execute if score #mode wl.v matches 0 if score #far wl.v matches 0 run data modify storage wl:gun s.mode set value {text:"AUTO",font:"wl:hud",color:"white"}
execute if score #mode wl.v matches 0 if score #far wl.v matches 1 run data modify storage wl:gun s.mode set value {text:"AUTO",font:"wl:hud",color:"white"}
execute if score #mode wl.v matches 1 if score #far wl.v matches 0 run data modify storage wl:gun s.mode set value {text:"BURST",font:"wl:hud",color:"white"}
execute if score #mode wl.v matches 1 if score #far wl.v matches 1 run data modify storage wl:gun s.mode set value {text:"BURST",font:"wl:hud",color:"white"}
execute if score #mode wl.v matches 2 if score #far wl.v matches 0 run data modify storage wl:gun s.mode set value {text:"SINGLE",font:"wl:hud",color:"white"}
execute if score #mode wl.v matches 2 if score #far wl.v matches 1 run data modify storage wl:gun s.mode set value {text:"SINGLE",font:"wl:hud",color:"white"}
