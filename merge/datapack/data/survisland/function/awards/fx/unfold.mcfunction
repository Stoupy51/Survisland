
# Opens @s along axis $(a) to its full size survisland.awards.sy (thousandths) over $(d) ticks
$execute store result entity @s transformation.scale[$(a)] float 0.001 run scoreboard players get @s survisland.awards.sy
$data merge entity @s {start_interpolation:0,interpolation_duration:$(d)}
