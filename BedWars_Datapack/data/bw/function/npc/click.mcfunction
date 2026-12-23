tag @a remove bw.clk
execute on target run tag @s add bw.clk
data remove entity @s interaction
execute if entity @s[tag=bw.nmenu] as @a[tag=bw.clk,limit=1] run function bw:menu/open
execute if entity @s[tag=bw.nshop] as @a[tag=bw.clk,limit=1,scores={bw.state=1}] at @s run title @s actionbar {text:"Click again to open the shop",color:"yellow"}
execute if entity @s[tag=bw.nupg] as @a[tag=bw.clk,limit=1,scores={bw.state=1}] at @s run title @s actionbar {text:"Click again to open the shop",color:"aqua"}
