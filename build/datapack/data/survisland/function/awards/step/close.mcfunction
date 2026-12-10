
#> survisland:awards/step/close
#
# @executed	as the player & at current position
#
# @within	survisland:awards/next
#

# The end card folds away on the second click, so one stray click never empties the panel
execute if score #close survisland.awards.v matches 0 run title @s actionbar {text:"Clic droit encore une fois pour fermer le panneau",color:"gold"}
execute if score #close survisland.awards.v matches 0 run return run scoreboard players set #close survisland.awards.v 1
function survisland:awards/step/outro

