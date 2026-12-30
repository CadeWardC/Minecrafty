$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"engine"}] run return run function wl:ui/garage_bench/in_engine {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"v8"}] run return run function wl:ui/garage_bench/in_v8 {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"gearbox"}] run return run function wl:ui/garage_bench/in_gearbox {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"chassis"}] run return run function wl:ui/garage_bench/in_chassis {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"battery"}] run return run function wl:ui/garage_bench/in_battery {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"wheel"}] run return run function wl:ui/garage_bench/in_wheel {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"suspension"}] run return run function wl:ui/garage_bench/in_suspension {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"steel"}] run return run function wl:ui/garage_bench/in_steel {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"scrap"}] run return run function wl:ui/garage_bench/in_scrap {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) minecraft:glass run return run function wl:ui/garage_bench/in_glass {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"armor_plates"}] run return run function wl:ui/garage_bench/in_armor_plates {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"rubber"}] run return run function wl:ui/garage_bench/in_rubber {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"acid"}] run return run function wl:ui/garage_bench/in_acid {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"turret"}] run return run function wl:ui/garage_bench/in_turret {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) minecraft:gunpowder run return run function wl:ui/garage_bench/in_gunpowder {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"circuit"}] run return run function wl:ui/garage_bench/in_circuit {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"titanium"}] run return run function wl:ui/garage_bench/in_titanium {c:$(c)}
$function wl:ui/back {c:$(c)}
