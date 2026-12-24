tag @s add wl.found
execute store result score #x wl.v run data get entity @s Pos[0]
execute store result score #z wl.v run data get entity @s Pos[2]
tellraw @a [{selector:"@p",color:"green"},{"text": " found a safe zone", "color": "green"},{"text": " at x ", "color": "gray"},{score:{name:"#x",objective:"wl.v"},color:"white"},{"text": ", z ", "color": "gray"},{score:{name:"#z",objective:"wl.v"},color:"white"},{"text": ". Traders there take Scrap Metal.", "color": "gray"}]
