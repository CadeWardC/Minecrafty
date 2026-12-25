execute if data storage wl:gun h{mz:"silencer"} if items block ~ ~ ~ container.10 *[minecraft:custom_data~{uk:"on_silencer"}] run return 0
execute if data storage wl:gun h{mz:"choke"} if items block ~ ~ ~ container.10 *[minecraft:custom_data~{uk:"on_choke"}] run return 0
execute if data storage wl:gun h{mz:"long_barrel"} if items block ~ ~ ~ container.10 *[minecraft:custom_data~{uk:"on_long_barrel"}] run return 0
execute if data storage wl:gun h{mz:"bayonet"} if items block ~ ~ ~ container.10 *[minecraft:custom_data~{uk:"on_bayonet"}] run return 0
execute if data storage wl:gun h{mz:"silencer"} run function wl:ui/attach_bench/off_silencer
execute if data storage wl:gun h{mz:"choke"} run function wl:ui/attach_bench/off_choke
execute if data storage wl:gun h{mz:"long_barrel"} run function wl:ui/attach_bench/off_long_barrel
execute if data storage wl:gun h{mz:"bayonet"} run function wl:ui/attach_bench/off_bayonet
execute if items block ~ ~ ~ container.10 *[minecraft:custom_data~{ui:1b}] run item replace block ~ ~ ~ container.10 with minecraft:air
execute if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"silencer"}] run return run function wl:ui/attach_bench/on_silencer
execute if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"choke"}] run return run function wl:ui/attach_bench/on_choke
execute if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"long_barrel"}] run return run function wl:ui/attach_bench/on_long_barrel
execute if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"bayonet"}] run return run function wl:ui/attach_bench/on_bayonet
execute if items block ~ ~ ~ container.10 * run function wl:ui/attach_bench/sort {c:10}
