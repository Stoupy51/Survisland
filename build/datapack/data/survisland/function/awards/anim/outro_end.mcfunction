
#> survisland:awards/anim/outro_end
#
# @within	survisland:awards/anim/outro
#

# The end card's outro closes the panel, any other one moves on to the next award
execute if score #step survisland.awards.v matches 4 run return run function survisland:awards/clear
function survisland:awards/clear
scoreboard players add #award survisland.awards.v 1
function survisland:awards/show_current

