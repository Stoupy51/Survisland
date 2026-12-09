
#> survisland:awards/step/nominees
#
# @executed	as the player & at current position
#
# @within	survisland:awards/next
#			survisland:awards/prev
#

scoreboard players set #r survisland.awards.v 0
function survisland:awards/build/rows
scoreboard players set #step survisland.awards.v 2
scoreboard players set #anim survisland.awards.v 2
function survisland:awards/anim/start

