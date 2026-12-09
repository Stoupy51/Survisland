
#> survisland:awards/anim/nominees
#
# @within	survisland:awards/anim/tick
#

# Row r starts at frame 1 + 4r, top row first: its rail grows from the left while its name fades in
execute as @e[tag=survisland.awards.unfold] run function survisland:awards/anim/nominee

scoreboard players operation #end survisland.awards.v = #k survisland.awards.v
scoreboard players operation #end survisland.awards.v *= #4 survisland.awards.v
scoreboard players add #end survisland.awards.v 4
execute if score #t survisland.awards.v > #end survisland.awards.v run scoreboard players set #anim survisland.awards.v 0

