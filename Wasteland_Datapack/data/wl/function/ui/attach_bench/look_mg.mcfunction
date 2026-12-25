execute if data storage wl:gun h{mg:"ext_mag"} if items block ~ ~ ~ container.21 *[minecraft:custom_data~{uk:"on_ext_mag"}] run return 0
execute if data storage wl:gun h{mg:"quick_mag"} if items block ~ ~ ~ container.21 *[minecraft:custom_data~{uk:"on_quick_mag"}] run return 0
execute if data storage wl:gun h{mg:"shell_holder"} if items block ~ ~ ~ container.21 *[minecraft:custom_data~{uk:"on_shell_holder"}] run return 0
execute if data storage wl:gun h{mg:"ext_mag"} run function wl:ui/attach_bench/off_ext_mag
execute if data storage wl:gun h{mg:"quick_mag"} run function wl:ui/attach_bench/off_quick_mag
execute if data storage wl:gun h{mg:"shell_holder"} run function wl:ui/attach_bench/off_shell_holder
execute if items block ~ ~ ~ container.21 *[minecraft:custom_data~{ui:1b}] run item replace block ~ ~ ~ container.21 with minecraft:air
execute if items block ~ ~ ~ container.21 *[minecraft:custom_data~{wl:"ext_mag"}] run return run function wl:ui/attach_bench/on_ext_mag
execute if items block ~ ~ ~ container.21 *[minecraft:custom_data~{wl:"quick_mag"}] run return run function wl:ui/attach_bench/on_quick_mag
execute if items block ~ ~ ~ container.21 *[minecraft:custom_data~{wl:"shell_holder"}] run return run function wl:ui/attach_bench/on_shell_holder
execute if items block ~ ~ ~ container.21 * run function wl:ui/attach_bench/sort {c:21}
