
#> survisland:awards/anim/tick
#
# @within	survisland:awards/anim/frame
#			survisland:awards/anim/skip
#

scoreboard players add #t survisland.awards.v 1
execute if score #anim survisland.awards.v matches 1 run function survisland:awards/anim/title
execute if score #anim survisland.awards.v matches 2 run function survisland:awards/anim/nominees
execute if score #anim survisland.awards.v matches 3 run function survisland:awards/anim/reveal
execute if score #anim survisland.awards.v matches 4 run function survisland:awards/anim/outro

