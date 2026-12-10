
#> survisland:awards/menu/goto
#
# @executed	as the player & at current position
#
# @within	advancement survisland:awards_goto
#

advancement revoke @s only survisland:awards_goto
execute store result storage survisland:awards temp.goto.i int 1 run scoreboard players remove @s survisland.awards.goto 1
scoreboard players reset @s survisland.awards.goto
function survisland:awards/show with storage survisland:awards temp.goto

