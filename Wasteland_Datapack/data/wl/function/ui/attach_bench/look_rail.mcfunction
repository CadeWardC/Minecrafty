execute if data storage wl:gun h{rail:"flashlight"} if items block ~ ~ ~ container.20 *[minecraft:custom_data~{uk:"on_flashlight"}] run return 0
execute if data storage wl:gun h{rail:"laser"} if items block ~ ~ ~ container.20 *[minecraft:custom_data~{uk:"on_laser"}] run return 0
execute if data storage wl:gun h{rail:"launcher"} if items block ~ ~ ~ container.20 *[minecraft:custom_data~{uk:"on_launcher"}] run return 0
execute if data storage wl:gun h{rail:"foregrip"} if items block ~ ~ ~ container.20 *[minecraft:custom_data~{uk:"on_foregrip"}] run return 0
execute if data storage wl:gun h{rail:"bipod"} if items block ~ ~ ~ container.20 *[minecraft:custom_data~{uk:"on_bipod"}] run return 0
execute if data storage wl:gun h{rail:"flashlight"} run function wl:ui/attach_bench/off_flashlight
execute if data storage wl:gun h{rail:"laser"} run function wl:ui/attach_bench/off_laser
execute if data storage wl:gun h{rail:"launcher"} run function wl:ui/attach_bench/off_launcher
execute if data storage wl:gun h{rail:"foregrip"} run function wl:ui/attach_bench/off_foregrip
execute if data storage wl:gun h{rail:"bipod"} run function wl:ui/attach_bench/off_bipod
execute if items block ~ ~ ~ container.20 *[minecraft:custom_data~{ui:1b}] run item replace block ~ ~ ~ container.20 with minecraft:air
execute if items block ~ ~ ~ container.20 *[minecraft:custom_data~{wl:"flashlight"}] run return run function wl:ui/attach_bench/on_flashlight
execute if items block ~ ~ ~ container.20 *[minecraft:custom_data~{wl:"laser"}] run return run function wl:ui/attach_bench/on_laser
execute if items block ~ ~ ~ container.20 *[minecraft:custom_data~{wl:"launcher"}] run return run function wl:ui/attach_bench/on_launcher
execute if items block ~ ~ ~ container.20 *[minecraft:custom_data~{wl:"foregrip"}] run return run function wl:ui/attach_bench/on_foregrip
execute if items block ~ ~ ~ container.20 *[minecraft:custom_data~{wl:"bipod"}] run return run function wl:ui/attach_bench/on_bipod
execute if items block ~ ~ ~ container.20 * run function wl:ui/attach_bench/sort {c:20}
