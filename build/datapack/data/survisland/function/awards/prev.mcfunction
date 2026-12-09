
#> survisland:awards/prev
#
# @executed	as the player & at current position
#
# @within	survisland:awards/remote
#

# Back one step on the same title card: the nominees leave, or the reveal goes back to the nominees animated again;
# a title goes back to the previous award, shown revealed at once
execute if score #anim survisland.awards.v matches 1.. run return fail
execute if score #step survisland.awards.v matches 2 run function survisland:awards/back/rows
execute if score #step survisland.awards.v matches 2 run return run scoreboard players set #step survisland.awards.v 1
execute if score #step survisland.awards.v matches 3 run function survisland:awards/back/rows
execute if score #step survisland.awards.v matches 3 run return run function survisland:awards/step/nominees
execute if score #award survisland.awards.v matches ..0 run return fail
scoreboard players remove #award survisland.awards.v 1
function survisland:awards/show_current
function survisland:awards/anim/skip
function survisland:awards/step/nominees
function survisland:awards/anim/skip
function survisland:awards/step/reveal
function survisland:awards/anim/skip

