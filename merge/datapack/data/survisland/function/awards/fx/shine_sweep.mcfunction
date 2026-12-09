
# The band brightens to a translucent white while it crosses the bar
execute store result entity @s transformation.translation[0] float 0.001 run scoreboard players get @s survisland.awards.wmax
data merge entity @s {background:-1862270977,start_interpolation:0,interpolation_duration:10}
