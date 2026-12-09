
#> survisland:awards/fx/pct
#
# @executed	as @e[tag=survisland.awards.pct]
#
# @within	survisland:awards/anim/grow [ as @e[tag=survisland.awards.pct] ]
#

# Follows the end of its bar and counts up to its percentage on the same curve
scoreboard players operation #w survisland.awards.v = @s survisland.awards.wmax
scoreboard players operation #w survisland.awards.v *= #e survisland.awards.v
scoreboard players operation #w survisland.awards.v /= #1000 survisland.awards.v
execute if score #w survisland.awards.v matches ..19 run scoreboard players set #w survisland.awards.v 20
scoreboard players operation #w survisland.awards.v += @s survisland.awards.ofs
execute store result entity @s transformation.translation[0] float 0.001 run scoreboard players get #w survisland.awards.v

scoreboard players operation #p survisland.awards.v = @s survisland.awards.pct
scoreboard players operation #p survisland.awards.v *= #e survisland.awards.v
scoreboard players operation #p survisland.awards.v /= #1000 survisland.awards.v
execute store result storage survisland:awards temp.at.p int 1 run scoreboard players get #p survisland.awards.v
function survisland:awards/fx/pct_text with storage survisland:awards temp.at
data merge entity @s {text_opacity:-1b,start_interpolation:0,interpolation_duration:3}

