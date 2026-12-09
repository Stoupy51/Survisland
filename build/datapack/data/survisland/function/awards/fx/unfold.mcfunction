
#> survisland:awards/fx/unfold
#
# @executed	as @e[tag=survisland.awards.backdrop]
#
# @within	survisland:awards/anim/title {a:1,d:8} [ as @e[tag=survisland.awards.backdrop] ]
#			survisland:awards/anim/nominee {a:0,d:6}
#
# @args		a (int)
#			d (int)
#

# Opens @s along axis $(a) to its full size survisland.awards.sy (thousandths) over $(d) ticks
$execute store result entity @s transformation.scale[$(a)] float 0.001 run scoreboard players get @s survisland.awards.sy
$data merge entity @s {start_interpolation:0,interpolation_duration:$(d)}

