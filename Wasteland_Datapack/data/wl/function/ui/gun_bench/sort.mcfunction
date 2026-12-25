$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"barrel"}] run return run function wl:ui/gun_bench/in_barrel {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"rifled_barrel"}] run return run function wl:ui/gun_bench/in_rifled_barrel {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"bolt"}] run return run function wl:ui/gun_bench/in_bolt {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"receiver"}] run return run function wl:ui/gun_bench/in_receiver {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"magazine"}] run return run function wl:ui/gun_bench/in_magazine {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"trigger"}] run return run function wl:ui/gun_bench/in_trigger {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"stock"}] run return run function wl:ui/gun_bench/in_stock {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"steel"}] run return run function wl:ui/gun_bench/in_steel {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"scrap"}] run return run function wl:ui/gun_bench/in_scrap {c:$(c)}
$function wl:ui/back {c:$(c)}
