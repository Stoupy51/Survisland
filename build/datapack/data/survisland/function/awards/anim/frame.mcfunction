
#> survisland:awards/anim/frame
#
# @within	survisland:awards/anim/start 1t replace [ scheduled ]
#			survisland:awards/anim/frame 1t replace [ scheduled ]
#

function survisland:awards/anim/tick
execute if score #anim survisland.awards.v matches 1.. run schedule function survisland:awards/anim/frame 1t replace

