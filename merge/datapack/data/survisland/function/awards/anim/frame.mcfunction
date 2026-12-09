
function survisland:awards/anim/tick
execute if score #anim survisland.awards.v matches 1.. run schedule function survisland:awards/anim/frame 1t replace
