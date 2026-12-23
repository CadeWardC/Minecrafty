$execute if entity @a[tag=bw.killer] run tellraw @a[tag=bw.in] ["",{selector:"@s"},{text:" was killed by ",color:"gray"},{selector:"@a[tag=bw.killer]"},{text:".",color:"gray"},$(fin)]
$execute unless entity @a[tag=bw.killer] run tellraw @a[tag=bw.in] ["",{selector:"@s"},{text:" fell or died.",color:"gray"},$(fin)]
