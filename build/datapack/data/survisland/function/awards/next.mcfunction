
#> survisland:awards/next
#
# @executed	as the player & at current position
#
# @within	survisland:awards/remote
#

# The host's single button: title, then nominees, then the reveal, then the next award
execute if score #anim survisland.awards.v matches 1.. run return fail
execute if score #step survisland.awards.v matches 4 run return run function survisland:awards/step/close
execute unless score #step survisland.awards.v matches 1.. run return run function survisland:awards/show_current
execute if score #step survisland.awards.v matches 1 run return run function survisland:awards/step/nominees
execute if score #step survisland.awards.v matches 2 run return run function survisland:awards/step/reveal
function survisland:awards/step/outro

