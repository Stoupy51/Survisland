
#> survisland:awards/fx/bar
#
# @executed	as @e[tag=survisland.awards.bar]
#
# @within	survisland:awards/anim/grow [ as @e[tag=survisland.awards.bar] ]
#

# Width = full width x ease, never under 0.02 block so a 0 % still shows a sliver
scoreboard players operation #w survisland.awards.v = @s survisland.awards.wmax
scoreboard players operation #w survisland.awards.v *= #e survisland.awards.v
scoreboard players operation #w survisland.awards.v /= #1000 survisland.awards.v
execute if score #w survisland.awards.v matches ..19 run scoreboard players set #w survisland.awards.v 20
execute store result entity @s transformation.scale[0] float 0.001 run scoreboard players get #w survisland.awards.v
# 3 ticks rather than 1: the client starts a blend on its own tick, which drifts against the server's, so two updates can land in one client tick
data merge entity @s {start_interpolation:0,interpolation_duration:3}

