
#> survisland:awards/clear
#
# @executed	as the player & at current position
#
# @within	survisland:awards/show
#			survisland:awards/anim/outro_end
#

kill @e[tag=survisland.awards.ui]
scoreboard players set #close survisland.awards.v 0
scoreboard players set #anim survisland.awards.v 0
scoreboard players set #step survisland.awards.v 0

