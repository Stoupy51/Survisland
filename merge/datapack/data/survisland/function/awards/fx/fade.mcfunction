
# Brings the text opacity of @s to $(o) while moving it $(by) thousandths of a block along axis $(a), over $(d) ticks.
# The client blends the signed byte, so a fade across 127 and -128 (alpha 128) is cut in two halves with an instant step between them,
# and a slide spread over both halves, most of it in the first, eases out.
$scoreboard players set #by survisland.awards.v $(by)
$execute store result score #x survisland.awards.v run data get entity @s transformation.translation[$(a)] 1000
scoreboard players operation #x survisland.awards.v += #by survisland.awards.v
$execute store result entity @s transformation.translation[$(a)] float 0.001 run scoreboard players get #x survisland.awards.v
$data merge entity @s {text_opacity:$(o),start_interpolation:0,interpolation_duration:$(d)}
